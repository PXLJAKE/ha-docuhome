"""Collect everything DocuHome documents from Home Assistant.

All sources are in memory (registries, states, loaded automations), so a run
is cheap: nothing is polled, nothing is read from disk except the dashboard
configs that Home Assistant itself loads from its storage.
"""

from __future__ import annotations

from dataclasses import dataclass, field
import logging
import re
from typing import Any

from homeassistant.config_entries import ConfigEntryState
from homeassistant.const import ATTR_ENTITY_ID, ATTR_FRIENDLY_NAME
from homeassistant.core import HomeAssistant
from homeassistant.helpers import (
    area_registry as ar,
    device_registry as dr,
    entity_registry as er,
    floor_registry as fr,
)
from homeassistant.loader import async_get_integrations

from .const import HELPER_DOMAINS

_LOGGER = logging.getLogger(__name__)

_ENTITY_ID_RE = re.compile(r"\b([a-z_][a-z0-9_]*)\.([a-z0-9_]+)\b")


@dataclass(slots=True)
class FloorInfo:
    id: str
    name: str
    level: int | None


@dataclass(slots=True)
class AreaInfo:
    id: str
    name: str
    floor_id: str | None


@dataclass(slots=True)
class EntityInfo:
    entity_id: str
    name: str
    device_id: str | None
    area_id: str | None
    platform: str
    category: str | None
    disabled: bool
    hidden: bool
    state: str | None


@dataclass(slots=True)
class DeviceInfo:
    id: str
    name: str
    manufacturer: str
    model: str
    sw_version: str
    area_id: str | None
    domains: list[str]
    connections: list[tuple[str, str]]
    via_device_id: str | None
    disabled: bool
    is_service: bool
    configuration_url: str
    entity_ids: list[str] = field(default_factory=list)


@dataclass(slots=True)
class IntegrationInfo:
    entry_id: str
    domain: str
    name: str
    title: str
    state: str
    reason: str
    disabled: bool
    device_count: int = 0
    entity_count: int = 0


@dataclass(slots=True)
class RunnableInfo:
    """An automation or a script."""

    entity_id: str
    name: str
    description: str
    state: str | None
    mode: str
    last_triggered: str | None
    config: dict[str, Any] | None
    entities: set[str]
    devices: set[str]
    areas: set[str]


@dataclass(slots=True)
class SceneInfo:
    entity_id: str
    name: str
    entities: set[str]


@dataclass(slots=True)
class HelperInfo:
    entity_id: str
    name: str
    domain: str
    state: str | None


@dataclass(slots=True)
class DashboardInfo:
    url_path: str | None
    title: str
    mode: str
    entities: set[str]
    missing: set[str] = field(default_factory=set)


@dataclass(slots=True)
class Snapshot:
    """Everything a document is built from."""

    location_name: str
    version: str
    floors: list[FloorInfo] = field(default_factory=list)
    areas: list[AreaInfo] = field(default_factory=list)
    devices: list[DeviceInfo] = field(default_factory=list)
    entities: dict[str, EntityInfo] = field(default_factory=dict)
    integrations: list[IntegrationInfo] = field(default_factory=list)
    automations: list[RunnableInfo] = field(default_factory=list)
    scripts: list[RunnableInfo] = field(default_factory=list)
    scenes: list[SceneInfo] = field(default_factory=list)
    helpers: list[HelperInfo] = field(default_factory=list)
    dashboards: list[DashboardInfo] = field(default_factory=list)
    known_ids: set[str] = field(default_factory=set)


def _state_name(hass: HomeAssistant, entity_id: str) -> str:
    state = hass.states.get(entity_id)
    if state and (name := state.attributes.get(ATTR_FRIENDLY_NAME)):
        return str(name)
    return entity_id


def _runnable(hass: HomeAssistant, component_key: str) -> list[RunnableInfo]:
    component = hass.data.get(component_key)
    if component is None:
        return []
    result: list[RunnableInfo] = []
    for entity in list(getattr(component, "entities", [])):
        raw = getattr(entity, "raw_config", None)
        config = dict(raw) if isinstance(raw, dict) else None
        state = hass.states.get(entity.entity_id)
        attrs = state.attributes if state else {}
        description = ""
        if config:
            description = str(config.get("description") or "")
        result.append(
            RunnableInfo(
                entity_id=entity.entity_id,
                name=_state_name(hass, entity.entity_id),
                description=description,
                state=state.state if state else None,
                mode=str((config or {}).get("mode", attrs.get("mode", "single"))),
                last_triggered=(str(attrs["last_triggered"]) if attrs.get("last_triggered") else None),
                config=config,
                entities=set(_safe_set(entity, "referenced_entities")),
                devices=set(_safe_set(entity, "referenced_devices")),
                areas=set(_safe_set(entity, "referenced_areas")),
            )
        )
    return sorted(result, key=lambda r: r.name.casefold())


def _safe_set(entity: Any, attr: str) -> set[str]:
    try:
        value = getattr(entity, attr, set())
    except Exception:  # noqa: BLE001 - a broken automation must not stop the run
        return set()
    return set(value or ())


# Keys whose value names an action like "light.turn_on", never an entity.
_ACTION_KEYS = frozenset({"service", "action", "perform_action"})


def _walk_strings(value: Any) -> list[tuple[str, bool]]:
    """All strings in a nested config, with a flag "this names an action"."""
    out: list[tuple[str, bool]] = []
    stack: list[tuple[Any, bool]] = [(value, False)]
    while stack:
        item, is_action = stack.pop()
        if isinstance(item, str):
            out.append((item, is_action))
        elif isinstance(item, dict):
            stack.extend((v, k in _ACTION_KEYS) for k, v in item.items())
        elif isinstance(item, (list, tuple)):
            stack.extend((v, False) for v in item)
    return out


_FULL_ID_RE = re.compile(r"^[a-z_][a-z0-9_]*\.[a-z0-9_]+$")


def find_entity_ids(
    value: Any, known: set[str], actions: frozenset[str] | set[str] = frozenset()
) -> tuple[set[str], set[str]]:
    """Find entity ids anywhere in a nested config.

    Returns (used, missing). "used" are existing entities found anywhere,
    also inside templates. "missing" are values that are exactly an entity id
    of a known domain but do not exist, e.g. a card for a deleted sensor.
    Only exact values count as missing, so file names like "image.png" in a
    picture card never cause a false alarm. Actions such as "light.turn_on"
    look like entity ids too, so they are left out: by their key and by the
    list of actions Home Assistant knows ("actions").
    """
    domains = {eid.split(".", 1)[0] for eid in known}
    used: set[str] = set()
    missing: set[str] = set()
    for text, is_action in _walk_strings(value):
        if _FULL_ID_RE.match(text):
            if text in known:
                used.add(text)
            elif not is_action and text not in actions and text.split(".", 1)[0] in domains:
                missing.add(text)
            continue
        for match in _ENTITY_ID_RE.finditer(text):
            if match.group(0) in known:
                used.add(match.group(0))
    return used, missing


async def _dashboards(hass: HomeAssistant, known: set[str]) -> list[DashboardInfo]:
    lovelace = hass.data.get("lovelace")
    dashboards = getattr(lovelace, "dashboards", None)
    if not dashboards:
        return []
    actions = {
        f"{domain}.{name}" for domain, names in hass.services.async_services_internal().items() for name in names
    }
    result: list[DashboardInfo] = []
    for url_path, dash in list(dashboards.items()):
        if url_path in ("map",):
            continue
        try:
            config = await dash.async_load(False)
        except Exception:  # noqa: BLE001 - e.g. auto generated default dashboard
            continue
        if not isinstance(config, dict):
            continue
        meta = getattr(dash, "config", None) or {}
        title = str(meta.get("title") or config.get("title") or url_path or "Overview")
        used, missing = find_entity_ids(config.get("views", config), known, actions)
        result.append(
            DashboardInfo(
                url_path=url_path,
                title=title,
                mode=str(getattr(dash, "mode", "storage")),
                entities=used,
                missing=missing,
            )
        )
    return sorted(result, key=lambda d: d.title.casefold())


async def async_collect(hass: HomeAssistant) -> Snapshot:
    """Build a snapshot of the current Home Assistant setup."""
    from homeassistant.const import __version__ as ha_version

    snap = Snapshot(location_name=hass.config.location_name, version=ha_version)

    floor_reg = fr.async_get(hass)
    area_reg = ar.async_get(hass)
    dev_reg = dr.async_get(hass)
    ent_reg = er.async_get(hass)

    snap.floors = sorted(
        (FloorInfo(f.floor_id, f.name, f.level) for f in floor_reg.async_list_floors()),
        key=lambda f: (f.level if f.level is not None else 999, f.name.casefold()),
    )
    snap.areas = sorted(
        (AreaInfo(a.id, a.name, a.floor_id) for a in area_reg.async_list_areas()),
        key=lambda a: a.name.casefold(),
    )

    entry_domain: dict[str, str] = {}
    for entry in hass.config_entries.async_entries():
        entry_domain[entry.entry_id] = entry.domain

    devices: dict[str, DeviceInfo] = {}
    for dev in dev_reg.devices.values():
        devices[dev.id] = DeviceInfo(
            id=dev.id,
            name=dev.name_by_user or dev.name or dev.model or dev.id[:8],
            manufacturer=dev.manufacturer or "",
            model=dev.model or "",
            sw_version=dev.sw_version or "",
            area_id=dev.area_id,
            domains=sorted({entry_domain[e] for e in dev.config_entries if e in entry_domain}),
            connections=sorted((str(c[0]), str(c[1])) for c in dev.connections),
            via_device_id=dev.via_device_id,
            disabled=dev.disabled_by is not None,
            is_service=dev.entry_type is dr.DeviceEntryType.SERVICE,
            configuration_url=str(dev.configuration_url or ""),
        )

    for ent in ent_reg.entities.values():
        device = devices.get(ent.device_id) if ent.device_id else None
        state = hass.states.get(ent.entity_id)
        snap.entities[ent.entity_id] = EntityInfo(
            entity_id=ent.entity_id,
            name=(
                (state.attributes.get(ATTR_FRIENDLY_NAME) if state else None)
                or ent.name
                or ent.original_name
                or ent.entity_id
            ),
            device_id=ent.device_id,
            area_id=ent.area_id or (device.area_id if device else None),
            platform=ent.platform,
            category=ent.entity_category.value if ent.entity_category else None,
            disabled=ent.disabled_by is not None,
            hidden=ent.hidden_by is not None,
            state=state.state if state else None,
        )
        if device:
            device.entity_ids.append(ent.entity_id)

    # Entities without a registry entry (YAML, old style templates, ...).
    for state in hass.states.async_all():
        if state.entity_id not in snap.entities:
            snap.entities[state.entity_id] = EntityInfo(
                entity_id=state.entity_id,
                name=str(state.attributes.get(ATTR_FRIENDLY_NAME) or state.entity_id),
                device_id=None,
                area_id=None,
                platform=state.domain,
                category=None,
                disabled=False,
                hidden=False,
                state=state.state,
            )

    snap.devices = sorted(devices.values(), key=lambda d: d.name.casefold())
    snap.known_ids = set(snap.entities)

    # Integrations with their human readable names.
    entries = hass.config_entries.async_entries()
    domains = {e.domain for e in entries}
    loaded = await async_get_integrations(hass, domains)
    dev_count: dict[str, int] = {}
    for dev in dev_reg.devices.values():
        for entry_id in dev.config_entries:
            dev_count[entry_id] = dev_count.get(entry_id, 0) + 1
    ent_count: dict[str, int] = {}
    for ent in ent_reg.entities.values():
        if ent.config_entry_id:
            ent_count[ent.config_entry_id] = ent_count.get(ent.config_entry_id, 0) + 1
    for entry in entries:
        integration = loaded.get(entry.domain)
        name = getattr(integration, "name", None) or entry.domain
        state = entry.state
        snap.integrations.append(
            IntegrationInfo(
                entry_id=entry.entry_id,
                domain=entry.domain,
                name=str(name),
                title=entry.title,
                state=state.value if isinstance(state, ConfigEntryState) else str(state),
                reason=str(entry.reason or ""),
                disabled=entry.disabled_by is not None,
                device_count=dev_count.get(entry.entry_id, 0),
                entity_count=ent_count.get(entry.entry_id, 0),
            )
        )
    snap.integrations.sort(key=lambda i: (i.name.casefold(), i.title.casefold()))

    snap.automations = _runnable(hass, "automation")
    snap.scripts = _runnable(hass, "script")

    for state in hass.states.async_all("scene"):
        ids = state.attributes.get(ATTR_ENTITY_ID) or []
        snap.scenes.append(
            SceneInfo(
                entity_id=state.entity_id,
                name=_state_name(hass, state.entity_id),
                entities={e for e in ids if isinstance(e, str)},
            )
        )
    snap.scenes.sort(key=lambda s: s.name.casefold())

    for state in hass.states.async_all(list(HELPER_DOMAINS)):
        snap.helpers.append(
            HelperInfo(
                entity_id=state.entity_id,
                name=_state_name(hass, state.entity_id),
                domain=state.domain,
                state=state.state,
            )
        )
    snap.helpers.sort(key=lambda h: (h.domain, h.name.casefold()))

    snap.dashboards = await _dashboards(hass, snap.known_ids)

    return snap
