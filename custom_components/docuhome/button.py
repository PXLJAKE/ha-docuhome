"""Button to build the documentation right now."""

from __future__ import annotations

from homeassistant.components.button import ButtonEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import DocuHomeConfigEntry
from .entity import DocuHomeEntity

PARALLEL_UPDATES = 1


async def async_setup_entry(
    hass: HomeAssistant,
    entry: DocuHomeConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    """Set up the button."""
    async_add_entities([DocuHomeGenerateButton(entry.runtime_data, "generate")])


class DocuHomeGenerateButton(DocuHomeEntity, ButtonEntity):
    """Builds the documentation when pressed."""

    async def async_press(self) -> None:
        """Build now."""
        await self.manager.async_generate("manual")
