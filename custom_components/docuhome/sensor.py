"""Sensors: when the documentation was built, issues and changes."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from datetime import datetime
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorEntityDescription,
    SensorStateClass,
)
from homeassistant.const import EntityCategory
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import DocuHomeConfigEntry
from .entity import DocuHomeEntity
from .manager import DocuHomeManager, RunResult

MAX_LISTED = 20

PARALLEL_UPDATES = 0


@dataclass(frozen=True, kw_only=True)
class DocuHomeSensorDescription(SensorEntityDescription):
    """Describes a DocuHome sensor."""

    value_fn: Callable[[RunResult], Any]
    attrs_fn: Callable[[RunResult], dict[str, Any]] | None = None


SENSORS: tuple[DocuHomeSensorDescription, ...] = (
    DocuHomeSensorDescription(
        key="last_generated",
        device_class=SensorDeviceClass.TIMESTAMP,
        entity_category=EntityCategory.DIAGNOSTIC,
        value_fn=lambda r: r.generated,
        attrs_fn=lambda r: {
            "reason": r.reason,
            "duration_ms": r.duration_ms,
            "files_written": r.files_written,
            "output_dir": r.output_dir,
        },
    ),
    DocuHomeSensorDescription(
        key="problems",
        state_class=SensorStateClass.MEASUREMENT,
        value_fn=lambda r: r.counts["problems"],
        attrs_fn=lambda r: {
            "items": [{"what": p.title, "why": p.why, "todo": p.todo} for p in r.problems if p.severity == "warning"][
                :MAX_LISTED
            ]
        },
    ),
    DocuHomeSensorDescription(
        key="changes",
        value_fn=lambda r: r.counts["changes"],
        attrs_fn=lambda r: {"items": r.changes[:MAX_LISTED]},
    ),
)


async def async_setup_entry(
    hass: HomeAssistant,
    entry: DocuHomeConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the sensors."""
    async_add_entities(DocuHomeSensor(entry.runtime_data, d) for d in SENSORS)


class DocuHomeSensor(DocuHomeEntity, SensorEntity):
    """A DocuHome sensor."""

    entity_description: DocuHomeSensorDescription
    # Lists can be long and change often, keep them out of the database.
    _unrecorded_attributes = frozenset({"items", "output_dir", "files_written", "duration_ms"})

    def __init__(self, manager: DocuHomeManager, description: DocuHomeSensorDescription) -> None:
        """Initialize."""
        super().__init__(manager, description.key)
        self.entity_description = description

    @property
    def available(self) -> bool:
        """Available once the first document exists."""
        return self.manager.result is not None

    @property
    def native_value(self) -> datetime | int | None:
        """Current value."""
        if (result := self.manager.result) is None:
            return None
        return self.entity_description.value_fn(result)

    @property
    def extra_state_attributes(self) -> dict[str, Any] | None:
        """Details, e.g. the list of issues with explanation."""
        if (result := self.manager.result) is None or self.entity_description.attrs_fn is None:
            return None
        return self.entity_description.attrs_fn(result)
