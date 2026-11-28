"""Base entity for DocuHome."""

from __future__ import annotations

from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity import Entity

from .const import DOMAIN, NAME, PANEL_URL, SIGNAL_UPDATED
from .manager import DocuHomeManager


class DocuHomeEntity(Entity):
    """Common device and update handling."""

    _attr_has_entity_name = True
    _attr_should_poll = False

    def __init__(self, manager: DocuHomeManager, key: str) -> None:
        """Initialize."""
        self.manager = manager
        self._attr_translation_key = key
        self._attr_unique_id = f"{manager.entry.entry_id}_{key}"
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, manager.entry.entry_id)},
            name=NAME,
            manufacturer=NAME,
            entry_type=DeviceEntryType.SERVICE,
            configuration_url=f"homeassistant://{PANEL_URL}",
        )

    async def async_added_to_hass(self) -> None:
        """Update when a new document was built."""
        self.async_on_remove(
            async_dispatcher_connect(
                self.hass, f"{SIGNAL_UPDATED}_{self.manager.entry.entry_id}", self.async_write_ha_state
            )
        )
