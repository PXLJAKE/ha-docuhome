"""Build the document model from a snapshot.

This module has no Home Assistant imports, so it is easy to test and the
same logic always produces the same document for the same input.
"""

from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass, field
from typing import Any

from .collector import DeviceInfo, RunnableInfo, Snapshot
from .const import (
    ALL_SECTIONS,
    SECTION_AREAS,
    SECTION_AUTOMATIONS,
    SECTION_CHANGES,
    SECTION_DASHBOARDS,
    SECTION_DEVICES,
    SECTION_HELPERS,
    SECTION_INTEGRATIONS,
    SECTION_NETWORK,
    SECTION_OVERVIEW,
    SECTION_PROBLEMS,
    SECTION_SCENES,
    SECTION_SCRIPTS,
)
from .describe import Describer
from .model import BulletList, Callout, Card, Document, Heading, Paragraph, Section, Stat, Stats, Table

MAX_USED_IN = 5
MAX_NAMES = 6

T: dict[str, dict[str, str]] = {
    "de": {
        "title": "Dokumentation: {name}",
        "subtitle": "Automatisch erstellt von DocuHome",
        SECTION_OVERVIEW: "Überblick",
        SECTION_AREAS: "Etagen und Bereiche",
        SECTION_DEVICES: "Geräte",
        SECTION_INTEGRATIONS: "Integrationen",
        SECTION_AUTOMATIONS: "Automationen",
        SECTION_SCRIPTS: "Skripte",
        SECTION_SCENES: "Szenen",
        SECTION_HELPERS: "Helfer",
        SECTION_DASHBOARDS: "Dashboards",
        SECTION_NETWORK: "Netzwerk",
        SECTION_PROBLEMS: "Auffälligkeiten",
        SECTION_CHANGES: "Änderungen seit dem letzten Lauf",
        "intro": (
            "Diese Seite beschreibt dein Home Assistant: welche Räume es gibt, welche Geräte wo stehen, "
            "was jede Automation macht und wo etwas nicht stimmt. Sie wird automatisch neu erstellt, "
            "du musst nichts von Hand pflegen."
        ),
        "redacted": "Zum Schutz deiner Daten sind ausgeblendet: Passwörter und Schlüssel{extra}. Ausgeblendetes erscheint als •••.",
        "redacted_ip": "IP-Adressen",
        "redacted_mac": "MAC-Adressen",
        "redacted_email": "E-Mail-Adressen",
        "generated": "Erstellt am {date} mit Home Assistant {version}.",
        "what": "Was",
        "count": "Anzahl",
        "floors": "Etagen",
        "areas": "Bereiche",
        "devices": "Geräte",
        "entities": "Entitäten",
        "integrations": "Integrationen",
        "automations": "Automationen",
        "scripts": "Skripte",
        "scenes": "Szenen",
        "helpers": "Helfer",
        "dashboards": "Dashboards",
        "problems": "Auffälligkeiten",
        "area": "Bereich",
        "floor": "Etage",
        "no_floor": "Ohne Etage",
        "no_area": "Ohne Bereich",
        "services": "Dienste (ohne festen Ort)",
        "device": "Gerät",
        "maker_model": "Hersteller · Modell",
        "integration": "Integration",
        "firmware": "Firmware",
        "used_in": "Benutzt in",
        "entry": "Eintrag",
        "status": "Status",
        "state_loaded": "läuft",
        "state_setup_error": "Fehler beim Start",
        "state_setup_retry": "versucht es erneut",
        "state_not_loaded": "nicht geladen",
        "state_failed_unload": "hängt beim Entladen",
        "state_migration_error": "Fehler beim Update",
        "state_setup_in_progress": "startet gerade",
        "state_disabled": "deaktiviert",
        "disabled": " (deaktiviert)",
        "when": "Wann",
        "only_if": "Nur wenn",
        "then": "Dann",
        "steps": "Ablauf",
        "affects": "Betrifft",
        "mode": "Modus",
        "last_triggered": "Zuletzt ausgelöst",
        "never": "noch nie",
        "badge_on": "aktiv",
        "badge_off": "ausgeschaltet",
        "badge_broken": "fehlerhaft",
        "is_off": "Diese Automation ist ausgeschaltet und läuft gerade nicht.",
        "is_unavailable": "Diese Automation ist fehlerhaft und kann nicht laufen.",
        "no_config": "Home Assistant gibt den Inhalt hier nicht heraus. Darum steht hier nur der Name.",
        "no_items": "Keine vorhanden.",
        "scene": "Szene",
        "helper": "Helfer",
        "type": "Typ",
        "value": "Wert",
        "dashboard": "Dashboard",
        "path": "Pfad",
        "cards_entities": "Entitäten auf Karten",
        "missing": "Fehlende Entitäten",
        "addresses": "Adressen",
        "network_intro": "Alle Geräte, von denen Home Assistant eine Netzwerk-Adresse kennt.",
        "problems_none": "Alles in Ordnung: DocuHome hat nichts Auffälliges gefunden.",
        "problems_intro": "Hier steht, was nicht rund läuft, warum das so ist und was du tun kannst.",
        "hints": "Hinweise",
        "why": "Warum",
        "todo": "Was tun",
        "p_integration": "Integration „{n}“ ({t}): {s}",
        "p_integration_why": "Home Assistant konnte sie nicht richtig starten.{r}",
        "p_integration_todo": "Unter Einstellungen → Geräte & Dienste neu laden oder neu anmelden.",
        "p_unavailable": "{d}: {n} Entität(en) nicht verfügbar",
        "p_unavailable_why": "Home Assistant bekommt keine Werte. Meist ist das Gerät aus, außer Reichweite oder die Batterie ist leer.",
        "p_unavailable_todo": "Gerät prüfen. Wird es nicht mehr genutzt, löschen oder deaktivieren.",
        "p_broken": "{k} „{n}“ ist fehlerhaft",
        "p_broken_why": "Die Einstellungen sind ungültig, deshalb läuft sie nicht.",
        "p_broken_todo": "Öffnen und speichern, Home Assistant zeigt dann den Fehler an.",
        "p_missing": "{k} „{n}“ nutzt {e}",
        "p_missing_why": "Diese Entität gibt es nicht mehr, sie wurde gelöscht oder umbenannt. Dieser Teil läuft ins Leere.",
        "p_missing_todo": "Die neue Entität eintragen oder den Teil entfernen.",
        "h_no_area": "{n} Gerät(e) ohne Bereich: {l}",
        "h_no_area_why": "Ohne Bereich tauchen sie in Raum-Ansichten und Sprachbefehlen nicht auf.",
        "kind_automation": "Automation",
        "kind_script": "Skript",
        "kind_scene": "Szene",
        "kind_dashboard": "Dashboard",
        "changes_first": "Das ist der erste Lauf. Ab dem nächsten Mal siehst du hier, was sich geändert hat.",
        "changes_none": "Seit dem letzten Lauf hat sich nichts geändert.",
        "added": "Neu",
        "removed": "Entfernt",
        "renamed": "Umbenannt",
        "c_areas": "Bereich",
        "c_devices": "Gerät",
        "c_integrations": "Integration",
        "c_automations": "Automation",
        "c_scripts": "Skript",
        "c_helpers": "Helfer",
        "c_dashboards": "Dashboard",
        "more": "+{n} weitere",
        "input_boolean": "Schalter",
        "input_number": "Zahl",
        "input_select": "Auswahl",
        "input_text": "Text",
        "input_datetime": "Datum/Zeit",
        "input_button": "Taste",
        "counter": "Zähler",
        "timer": "Timer",
        "schedule": "Zeitplan",
        "yes": "ja",
    },
    "en": {
        "title": "Documentation: {name}",
        "subtitle": "Generated automatically by DocuHome",
        SECTION_OVERVIEW: "Overview",
        SECTION_AREAS: "Floors and areas",
        SECTION_DEVICES: "Devices",
        SECTION_INTEGRATIONS: "Integrations",
        SECTION_AUTOMATIONS: "Automations",
        SECTION_SCRIPTS: "Scripts",
        SECTION_SCENES: "Scenes",
        SECTION_HELPERS: "Helpers",
        SECTION_DASHBOARDS: "Dashboards",
        SECTION_NETWORK: "Network",
        SECTION_PROBLEMS: "Issues",
        SECTION_CHANGES: "Changes since the last run",
        "intro": (
            "This page describes your Home Assistant: which rooms exist, which devices are where, "
            "what every automation does and where something is wrong. It is rebuilt automatically, "
            "you do not have to maintain anything by hand."
        ),
        "redacted": "To protect your data these are hidden: passwords and keys{extra}. Hidden parts show as •••.",
        "redacted_ip": "IP addresses",
        "redacted_mac": "MAC addresses",
        "redacted_email": "email addresses",
        "generated": "Generated on {date} with Home Assistant {version}.",
        "what": "What",
        "count": "Count",
        "floors": "Floors",
        "areas": "Areas",
        "devices": "Devices",
        "entities": "Entities",
        "integrations": "Integrations",
        "automations": "Automations",
        "scripts": "Scripts",
        "scenes": "Scenes",
        "helpers": "Helpers",
        "dashboards": "Dashboards",
        "problems": "Issues",
        "area": "Area",
        "floor": "Floor",
        "no_floor": "Without floor",
        "no_area": "Without area",
        "services": "Services (no fixed place)",
        "device": "Device",
        "maker_model": "Manufacturer · model",
        "integration": "Integration",
        "firmware": "Firmware",
        "used_in": "Used in",
        "entry": "Entry",
        "status": "Status",
        "state_loaded": "running",
        "state_setup_error": "failed to start",
        "state_setup_retry": "retrying",
        "state_not_loaded": "not loaded",
        "state_failed_unload": "stuck while unloading",
        "state_migration_error": "update failed",
        "state_setup_in_progress": "starting",
        "state_disabled": "disabled",
        "disabled": " (disabled)",
        "when": "When",
        "only_if": "Only if",
        "then": "Then",
        "steps": "Steps",
        "affects": "Affects",
        "mode": "Mode",
        "last_triggered": "Last triggered",
        "never": "never",
        "badge_on": "active",
        "badge_off": "turned off",
        "badge_broken": "broken",
        "is_off": "This automation is turned off and does not run right now.",
        "is_unavailable": "This automation is broken and cannot run.",
        "no_config": "Home Assistant does not provide the content here, so only the name is shown.",
        "no_items": "None.",
        "scene": "Scene",
        "helper": "Helper",
        "type": "Type",
        "value": "Value",
        "dashboard": "Dashboard",
        "path": "Path",
        "cards_entities": "Entities on cards",
        "missing": "Missing entities",
        "addresses": "Addresses",
        "network_intro": "All devices for which Home Assistant knows a network address.",
        "problems_none": "All good: DocuHome found nothing unusual.",
        "problems_intro": "What is not running smoothly, why, and what you can do.",
        "hints": "Hints",
        "why": "Why",
        "todo": "What to do",
        "p_integration": "Integration “{n}” ({t}): {s}",
        "p_integration_why": "Home Assistant could not start it properly.{r}",
        "p_integration_todo": "Reload it or sign in again under Settings → Devices & services.",
        "p_unavailable": "{d}: {n} entit(y/ies) unavailable",
        "p_unavailable_why": "Home Assistant gets no values. Usually the device is off, out of range or the battery is empty.",
        "p_unavailable_todo": "Check the device. If it is no longer used, delete or disable it.",
        "p_broken": "{k} “{n}” is broken",
        "p_broken_why": "Its configuration is invalid, so it does not run.",
        "p_broken_todo": "Open and save it, Home Assistant then shows the error.",
        "p_missing": "{k} “{n}” uses {e}",
        "p_missing_why": "This entity no longer exists, it was deleted or renamed. This part does nothing.",
        "p_missing_todo": "Enter the new entity or remove that part.",
        "h_no_area": "{n} device(s) without area: {l}",
        "h_no_area_why": "Without an area they do not show up in room views and voice commands.",
        "kind_automation": "Automation",
        "kind_script": "Script",
        "kind_scene": "Scene",
        "kind_dashboard": "Dashboard",
        "changes_first": "This is the first run. From the next run on you will see here what changed.",
        "changes_none": "Nothing changed since the last run.",
        "added": "New",
        "removed": "Removed",
        "renamed": "Renamed",
        "c_areas": "Area",
        "c_devices": "Device",
        "c_integrations": "Integration",
        "c_automations": "Automation",
        "c_scripts": "Script",
        "c_helpers": "Helper",
        "c_dashboards": "Dashboard",
        "more": "+{n} more",
        "input_boolean": "Toggle",
        "input_number": "Number",
        "input_select": "Dropdown",
        "input_text": "Text",
        "input_datetime": "Date/time",
        "input_button": "Button",
        "counter": "Counter",
        "timer": "Timer",
        "schedule": "Schedule",
        "yes": "yes",
    },
}

_BROKEN_ENTRY_STATES = {"setup_error", "setup_retry", "migration_error", "failed_unload"}


@dataclass(slots=True)
class BuildOptions:
    """Options for building the document."""

    language: str = "de"
    sections: list[str] = field(default_factory=lambda: list(ALL_SECTIONS))
    hide_diagnostic: bool = True
    redacted_labels: list[str] = field(default_factory=list)
    generated: str = ""


@dataclass(slots=True)
class Problem:
    """Something that is not right, with an explanation."""

    severity: str  # "warning" or "hint"
    title: str
    why: str
    todo: str


@dataclass(slots=True)
class BuildResult:
    """Everything the builder produces."""

    document: Document
    problems: list[Problem]
    changes: list[str]
    summary: dict[str, dict[str, str]]
    counts: dict[str, int]


def _limit(names: list[str], t: dict[str, str], limit: int = MAX_NAMES) -> str:
    names = sorted(dict.fromkeys(names), key=str.casefold)
    if len(names) <= limit:
        return ", ".join(names)
    return ", ".join(names[:limit]) + ", " + t["more"].format(n=len(names) - limit)


def build_summary(snap: Snapshot) -> dict[str, dict[str, str]]:
    """Small id → name maps, stored to detect changes on the next run."""
    return {
        "areas": {a.id: a.name for a in snap.areas},
        "devices": {d.id: d.name for d in snap.devices if not d.is_service},
        "integrations": {i.entry_id: f"{i.name} ({i.title})" for i in snap.integrations},
        "automations": {a.entity_id: a.name for a in snap.automations},
        "scripts": {s.entity_id: s.name for s in snap.scripts},
        "helpers": {h.entity_id: h.name for h in snap.helpers},
        "dashboards": {str(d.url_path): d.title for d in snap.dashboards},
    }


def diff_summaries(
    old: dict[str, dict[str, str]] | None, new: dict[str, dict[str, str]], t: dict[str, str]
) -> list[str]:
    """Human readable list of what changed."""
    if old is None:
        return []
    lines: list[str] = []
    for key, new_items in new.items():
        old_items = old.get(key, {})
        label = t.get(f"c_{key}", key)
        for item_id, name in new_items.items():
            if item_id not in old_items:
                lines.append(f"{t['added']}: {label} **{name}**")
            elif old_items[item_id] != name:
                lines.append(f"{t['renamed']}: {label} **{old_items[item_id]}** → **{name}**")
        for item_id, name in old_items.items():
            if item_id not in new_items:
                lines.append(f"{t['removed']}: {label} **{name}**")
    return lines


class _Builder:
    def __init__(self, snap: Snapshot, opts: BuildOptions, previous: dict[str, Any] | None) -> None:
        self.snap = snap
        self.opts = opts
        self.previous = previous
        self.t = T.get(opts.language, T["en"])
        self.area_name = {a.id: a.name for a in snap.areas}
        self.device_by_id = {d.id: d for d in snap.devices}
        self.integration_name = {i.domain: i.name for i in snap.integrations}
        self.describer = Describer(opts.language, self.entity_name, self.device_name)
        self.usage = self._usage()
        self.problems: list[Problem] = []

    # Lookups -------------------------------------------------------------
    def entity_name(self, entity_id: str) -> str:
        info = self.snap.entities.get(entity_id)
        if info and info.name != entity_id:
            return f"**{info.name}**"
        return f"`{entity_id}`"

    def device_name(self, device_id: str) -> str:
        dev = self.device_by_id.get(device_id)
        return f"**{dev.name}**" if dev else self.t["device"]

    def _usage(self) -> dict[str, list[str]]:
        """entity_id/device_id → where it is used."""
        t = self.t
        usage: dict[str, list[str]] = defaultdict(list)
        for kind, items in (("kind_automation", self.snap.automations), ("kind_script", self.snap.scripts)):
            for item in items:
                label = f"{t[kind]} {item.name}"
                for eid in item.entities:
                    usage[eid].append(label)
                for did in item.devices:
                    usage[did].append(label)
        for scene in self.snap.scenes:
            for eid in scene.entities:
                usage[eid].append(f"{t['kind_scene']} {scene.name}")
        for dash in self.snap.dashboards:
            for eid in dash.entities:
                usage[eid].append(f"{t['kind_dashboard']} {dash.title}")
        return usage

    def _visible_entities(self, dev: DeviceInfo) -> list[str]:
        ids = []
        for eid in dev.entity_ids:
            info = self.snap.entities.get(eid)
            if info is None or info.disabled:
                continue
            if self.opts.hide_diagnostic and info.category:
                continue
            ids.append(eid)
        return ids

    def _used_in(self, ids: list[str]) -> str:
        labels: list[str] = []
        for i in ids:
            labels.extend(self.usage.get(i, []))
        if not labels:
            return "–"
        return _limit(labels, self.t, MAX_USED_IN)

    def _floor_groups(self) -> list[tuple[str, list[str]]]:
        """(floor title, [area ids]) in floor order, areas without floor last."""
        groups: list[tuple[str, list[str]]] = []
        known_floors = {f.id for f in self.snap.floors}
        for floor in self.snap.floors:
            areas = [a.id for a in self.snap.areas if a.floor_id == floor.id]
            groups.append((floor.name, areas))
        rest = [a.id for a in self.snap.areas if a.floor_id not in known_floors]
        if rest:
            groups.append((self.t["no_floor"] if self.snap.floors else self.t["areas"], rest))
        return groups

    # Sections ------------------------------------------------------------
    def overview(self, counts: dict[str, int]) -> Section:
        t = self.t
        sec = Section(SECTION_OVERVIEW, t[SECTION_OVERVIEW])
        sec.blocks.append(Paragraph(t["intro"]))
        sec.blocks.append(Paragraph(t["generated"].format(date=self.opts.generated, version=self.snap.version)))
        extra = "".join(f", {label}" for label in self.opts.redacted_labels)
        sec.blocks.append(Callout("info", t["redacted"].format(extra=extra)))
        links = {
            "floors": SECTION_AREAS,
            "areas": SECTION_AREAS,
            "devices": SECTION_DEVICES,
            "entities": SECTION_DEVICES,
            "integrations": SECTION_INTEGRATIONS,
            "automations": SECTION_AUTOMATIONS,
            "scripts": SECTION_SCRIPTS,
            "scenes": SECTION_SCENES,
            "helpers": SECTION_HELPERS,
            "dashboards": SECTION_DASHBOARDS,
            "problems": SECTION_PROBLEMS,
        }
        wanted = set(self.opts.sections)
        stats = []
        for key, target in links.items():
            tone = "plain"
            if key == "problems":
                tone = "warning" if counts[key] else "ok"
            stats.append(Stat(t[key], str(counts[key]), target if target in wanted else None, tone))
        sec.blocks.append(Stats(stats, (t["what"], t["count"])))
        return sec

    def areas(self) -> Section:
        t = self.t
        sec = Section(SECTION_AREAS, t[SECTION_AREAS], count=len(self.snap.areas))
        dev_per_area: dict[str | None, int] = defaultdict(int)
        for dev in self.snap.devices:
            if not dev.is_service:
                dev_per_area[dev.area_id] += 1
        ent_per_area: dict[str | None, int] = defaultdict(int)
        for ent in self.snap.entities.values():
            if not ent.disabled:
                ent_per_area[ent.area_id] += 1
        groups = self._floor_groups()
        if not groups:
            sec.blocks.append(Paragraph(t["no_items"]))
            return sec
        for title, area_ids in groups:
            sec.blocks.append(Heading(title))
            rows = [[self.area_name[a], str(dev_per_area.get(a, 0)), str(ent_per_area.get(a, 0))] for a in area_ids]
            sec.blocks.append(
                Table([t["area"], t["devices"], t["entities"]], rows) if rows else Paragraph(t["no_items"])
            )
        return sec

    def devices(self) -> Section:
        t = self.t
        sec = Section(SECTION_DEVICES, t[SECTION_DEVICES], count=sum(1 for d in self.snap.devices if not d.is_service))
        by_area: dict[str | None, list[DeviceInfo]] = defaultdict(list)
        services: list[DeviceInfo] = []
        for dev in self.snap.devices:
            (services if dev.is_service else by_area[dev.area_id]).append(dev)

        def table(devs: list[DeviceInfo]) -> Table:
            rows = []
            for dev in devs:
                ents = self._visible_entities(dev)
                maker = " · ".join(p for p in (dev.manufacturer, dev.model) if p) or "–"
                integ = ", ".join(self.integration_name.get(d, d) for d in dev.domains) or "–"
                rows.append(
                    [
                        dev.name + (t["disabled"] if dev.disabled else ""),
                        maker,
                        integ,
                        dev.sw_version or "–",
                        str(len(ents)),
                        self._used_in([*ents, dev.id]),
                    ]
                )
            return Table(
                [t["device"], t["maker_model"], t["integration"], t["firmware"], t["entities"], t["used_in"]],
                rows,
            )

        for floor_title, area_ids in self._floor_groups():
            area_ids = [a for a in area_ids if by_area.get(a)]
            if not area_ids:
                continue
            sec.blocks.append(Heading(floor_title))
            for area_id in area_ids:
                sec.blocks.append(Heading(self.area_name[area_id], level=3))
                sec.blocks.append(table(by_area[area_id]))
        if by_area.get(None):
            sec.blocks.append(Heading(t["no_area"]))
            sec.blocks.append(table(by_area[None]))
        if services:
            sec.blocks.append(Heading(t["services"]))
            sec.blocks.append(table(services))
        if not self.snap.devices:
            sec.blocks.append(Paragraph(t["no_items"]))
        return sec

    def integrations(self) -> Section:
        t = self.t
        sec = Section(SECTION_INTEGRATIONS, t[SECTION_INTEGRATIONS], count=len(self.snap.integrations))
        rows = []
        tones: dict[str, str] = {}
        for integ in self.snap.integrations:
            state = "state_disabled" if integ.disabled else f"state_{integ.state}"
            if integ.disabled or integ.state == "not_loaded":
                tone = "muted"
            elif integ.state == "loaded":
                tone = "ok"
            elif integ.state in _BROKEN_ENTRY_STATES:
                tone = "error"
            else:
                tone = "warning"
            tones[t.get(state, integ.state)] = tone
            rows.append(
                [
                    integ.name,
                    integ.title,
                    t.get(state, integ.state),
                    str(integ.device_count),
                    str(integ.entity_count),
                ]
            )
        sec.blocks.append(
            Table([t["integration"], t["entry"], t["status"], t["devices"], t["entities"]], rows, {2: tones})
            if rows
            else Paragraph(t["no_items"])
        )
        return sec

    def _runnable_card(self, item: RunnableInfo, is_script: bool) -> Card:
        t = self.t
        d = self.describer
        card = Card(item.name, text=item.description)
        if item.state == "unavailable":
            card.tone = "warning"
            card.badges.append((t["badge_broken"], "error"))
            card.notes.append(("warning", t["is_unavailable"]))
        elif not is_script:
            if item.state == "off":
                card.tone = "muted"
                card.badges.append((t["badge_off"], "muted"))
                card.notes.append(("warning", t["is_off"]))
            else:
                card.badges.append((t["badge_on"], "ok"))
        if item.config is None:
            card.notes.append(("info", t["no_config"]))
        else:
            if bp := d.blueprint_of(item.config):
                card.notes.append(("info", bp))
            if not is_script:
                if triggers := d.triggers_of(item.config):
                    card.rows.append((t["when"], triggers))
                if conditions := d.conditions_of(item.config):
                    card.rows.append((t["only_if"], conditions))
                if actions := d.actions_of(item.config):
                    card.rows.append((t["then"], actions))
            elif steps := d.actions_of(item.config, "sequence"):
                card.rows.append((t["steps"], steps))
        meta: list[str] = []
        affected = [self.entity_name(e).strip("*`") for e in item.entities]
        affected += [self.device_name(dv).strip("*") for dv in item.devices]
        affected += [self.area_name.get(a, a) for a in item.areas]
        if affected:
            meta.append(f"{t['affects']}: {_limit(affected, t)}")
        meta.append(f"{t['mode']}: {item.mode}")
        if not is_script:
            meta.append(f"{t['last_triggered']}: {item.last_triggered or t['never']}")
        card.meta = " · ".join(meta)
        return card

    def runnables(self, key: str, items: list[RunnableInfo], is_script: bool) -> Section:
        sec = Section(key, self.t[key], count=len(items))
        if not items:
            sec.blocks.append(Paragraph(self.t["no_items"]))
        for item in items:
            sec.blocks.append(self._runnable_card(item, is_script))
        return sec

    def scenes(self) -> Section:
        t = self.t
        sec = Section(SECTION_SCENES, t[SECTION_SCENES], count=len(self.snap.scenes))
        rows = [
            [s.name, str(len(s.entities)), _limit([self.entity_name(e).strip("*`") for e in s.entities], t) or "–"]
            for s in self.snap.scenes
        ]
        sec.blocks.append(Table([t["scene"], t["count"], t["entities"]], rows) if rows else Paragraph(t["no_items"]))
        return sec

    def helpers(self) -> Section:
        t = self.t
        sec = Section(SECTION_HELPERS, t[SECTION_HELPERS], count=len(self.snap.helpers))
        rows = [
            [h.name, t.get(h.domain, h.domain), h.state or "–", self._used_in([h.entity_id])] for h in self.snap.helpers
        ]
        sec.blocks.append(
            Table([t["helper"], t["type"], t["value"], t["used_in"]], rows) if rows else Paragraph(t["no_items"])
        )
        return sec

    def dashboards(self) -> Section:
        t = self.t
        sec = Section(SECTION_DASHBOARDS, t[SECTION_DASHBOARDS], count=len(self.snap.dashboards))
        rows = [
            [d.title, f"/{d.url_path}" if d.url_path else "/lovelace", str(len(d.entities)), str(len(d.missing))]
            for d in self.snap.dashboards
        ]
        sec.blocks.append(
            Table([t["dashboard"], t["path"], t["cards_entities"], t["missing"]], rows)
            if rows
            else Paragraph(t["no_items"])
        )
        return sec

    def network(self) -> Section:
        t = self.t
        sec = Section(SECTION_NETWORK, t[SECTION_NETWORK])
        rows = []
        for dev in self.snap.devices:
            addresses = [v for kind, v in dev.connections if kind in ("mac", "bluetooth", "zigbee")]
            if (
                dev.configuration_url
                and "://" in dev.configuration_url
                and not dev.configuration_url.startswith("homeassistant://")
            ):
                addresses.insert(0, dev.configuration_url)
            if not addresses:
                continue
            rows.append(
                [
                    dev.name,
                    self.area_name.get(dev.area_id or "", "–"),
                    ", ".join(self.integration_name.get(d, d) for d in dev.domains) or "–",
                    ", ".join(addresses),
                ]
            )
        sec.blocks.append(Paragraph(t["network_intro"]))
        sec.blocks.append(
            Table([t["device"], t["area"], t["integration"], t["addresses"]], rows)
            if rows
            else Paragraph(t["no_items"])
        )
        return sec

    # Problems ------------------------------------------------------------
    def find_problems(self) -> None:
        t = self.t
        for integ in self.snap.integrations:
            if integ.disabled or integ.state not in _BROKEN_ENTRY_STATES:
                continue
            reason = f" ({integ.reason})" if integ.reason else ""
            self.problems.append(
                Problem(
                    "warning",
                    t["p_integration"].format(
                        n=integ.name, t=integ.title, s=t.get(f"state_{integ.state}", integ.state)
                    ),
                    t["p_integration_why"].format(r=reason),
                    t["p_integration_todo"],
                )
            )
        for dev in self.snap.devices:
            if dev.disabled:
                continue
            # DocuHome's own sensors are unavailable until the first run ends.
            unavailable = [
                e
                for e in self._visible_entities(dev)
                if self.snap.entities[e].state == "unavailable" and self.snap.entities[e].platform != "docuhome"
            ]
            if unavailable:
                self.problems.append(
                    Problem(
                        "warning",
                        t["p_unavailable"].format(d=dev.name, n=len(unavailable)),
                        t["p_unavailable_why"],
                        t["p_unavailable_todo"],
                    )
                )
        known = self.snap.known_ids
        for kind, items in (("kind_automation", self.snap.automations), ("kind_script", self.snap.scripts)):
            for item in items:
                if item.state == "unavailable":
                    self.problems.append(
                        Problem(
                            "warning",
                            t["p_broken"].format(k=t[kind], n=item.name),
                            t["p_broken_why"],
                            t["p_broken_todo"],
                        )
                    )
                missing = sorted(e for e in item.entities if e not in known and "." in e)
                if missing:
                    self._missing(t[kind], item.name, missing)
        for scene in self.snap.scenes:
            missing = sorted(e for e in scene.entities if e not in known)
            if missing:
                self._missing(t["kind_scene"], scene.name, missing)
        for dash in self.snap.dashboards:
            if dash.missing:
                self._missing(t["kind_dashboard"], dash.title, sorted(dash.missing))
        no_area = [d.name for d in self.snap.devices if not d.is_service and not d.disabled and d.area_id is None]
        if no_area:
            self.problems.append(
                Problem("hint", t["h_no_area"].format(n=len(no_area), l=_limit(no_area, t)), t["h_no_area_why"], "")
            )

    def _missing(self, kind: str, name: str, missing: list[str]) -> None:
        t = self.t
        ids = ", ".join(f"`{m}`" for m in missing[:MAX_NAMES])
        if len(missing) > MAX_NAMES:
            ids += ", " + t["more"].format(n=len(missing) - MAX_NAMES)
        self.problems.append(
            Problem("warning", t["p_missing"].format(k=kind, n=name, e=ids), t["p_missing_why"], t["p_missing_todo"])
        )

    def problems_section(self) -> Section:
        t = self.t
        sec = Section(SECTION_PROBLEMS, t[SECTION_PROBLEMS])
        warnings = [p for p in self.problems if p.severity == "warning"]
        hints = [p for p in self.problems if p.severity == "hint"]
        sec.count = len(warnings)
        if not warnings:
            sec.blocks.append(Callout("ok", t["problems_none"]))
        else:
            sec.blocks.append(Paragraph(t["problems_intro"]))
            for p in warnings:
                sec.blocks.append(Card(p.title, tone="warning", rows=[(t["why"], [p.why]), (t["todo"], [p.todo])]))
        if hints:
            sec.blocks.append(Heading(t["hints"]))
            for p in hints:
                sec.blocks.append(Card(p.title, tone="info", rows=[(t["why"], [p.why])]))
        return sec

    def changes_section(self, changes: list[str]) -> Section:
        t = self.t
        sec = Section(SECTION_CHANGES, t[SECTION_CHANGES])
        if self.previous is None:
            sec.blocks.append(Callout("info", t["changes_first"]))
        elif not changes:
            sec.blocks.append(Callout("ok", t["changes_none"]))
        else:
            sec.blocks.append(BulletList(changes))
        return sec


def build_document(snap: Snapshot, opts: BuildOptions, previous: dict[str, dict[str, str]] | None) -> BuildResult:
    """Build the full document, problem list and change list."""
    b = _Builder(snap, opts, previous)
    t = b.t
    b.find_problems()
    summary = build_summary(snap)
    changes = diff_summaries(previous, summary, t)
    counts = {
        "floors": len(snap.floors),
        "areas": len(snap.areas),
        "devices": sum(1 for d in snap.devices if not d.is_service),
        "entities": sum(1 for e in snap.entities.values() if not e.disabled),
        "integrations": len(snap.integrations),
        "automations": len(snap.automations),
        "scripts": len(snap.scripts),
        "scenes": len(snap.scenes),
        "helpers": len(snap.helpers),
        "dashboards": len(snap.dashboards),
        "problems": sum(1 for p in b.problems if p.severity == "warning"),
        "changes": len(changes),
    }
    builders = {
        SECTION_OVERVIEW: lambda: b.overview(counts),
        SECTION_AREAS: b.areas,
        SECTION_DEVICES: b.devices,
        SECTION_INTEGRATIONS: b.integrations,
        SECTION_AUTOMATIONS: lambda: b.runnables(SECTION_AUTOMATIONS, snap.automations, False),
        SECTION_SCRIPTS: lambda: b.runnables(SECTION_SCRIPTS, snap.scripts, True),
        SECTION_SCENES: b.scenes,
        SECTION_HELPERS: b.helpers,
        SECTION_DASHBOARDS: b.dashboards,
        SECTION_NETWORK: b.network,
        SECTION_PROBLEMS: b.problems_section,
        SECTION_CHANGES: lambda: b.changes_section(changes),
    }
    doc = Document(
        title=t["title"].format(name=snap.location_name),
        subtitle=t["subtitle"],
        generated=opts.generated,
        language=opts.language,
    )
    wanted = set(opts.sections) | {SECTION_OVERVIEW}
    for key in ALL_SECTIONS:
        if key in wanted:
            doc.sections.append(builders[key]())
    return BuildResult(doc, b.problems, changes, summary, counts)
