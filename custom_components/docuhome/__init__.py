"""DocuHome: readable documentation of your Home Assistant setup."""

from __future__ import annotations

from pathlib import Path

from homeassistant.components import frontend, panel_custom
from homeassistant.components.http import StaticPathConfig
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall, ServiceResponse, SupportsResponse
from homeassistant.exceptions import ServiceValidationError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.typing import ConfigType
from homeassistant.loader import async_get_integration

from .const import DOMAIN, NAME, PANEL_ICON, PANEL_JS, PANEL_URL, STATIC_URL
from .manager import DocuHomeManager
from .websocket import async_register_websocket

PLATFORMS: list[Platform] = [Platform.BUTTON, Platform.SENSOR]
CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

type DocuHomeConfigEntry = ConfigEntry[DocuHomeManager]

SERVICE_GENERATE = "generate"


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up things that exist once: service, websocket, static files."""
    await hass.http.async_register_static_paths(
        [StaticPathConfig(STATIC_URL, str(Path(__file__).parent / "frontend"), True)]
    )
    async_register_websocket(hass)

    async def _generate(call: ServiceCall) -> ServiceResponse:
        entries = hass.config_entries.async_loaded_entries(DOMAIN)
        if not entries:
            raise ServiceValidationError(translation_domain=DOMAIN, translation_key="not_loaded")
        result = await entries[0].runtime_data.async_generate("manual")
        return {
            "generated": result.generated.isoformat(),
            "problems": result.counts["problems"],
            "changes": result.counts["changes"],
            "files_written": result.files_written,
            "output_dir": result.output_dir,
        }

    hass.services.async_register(DOMAIN, SERVICE_GENERATE, _generate, supports_response=SupportsResponse.OPTIONAL)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: DocuHomeConfigEntry) -> bool:
    """Set up DocuHome from the UI."""
    manager = DocuHomeManager(hass, entry)
    entry.runtime_data = manager

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    await manager.async_start()

    integration = await async_get_integration(hass, DOMAIN)
    await panel_custom.async_register_panel(
        hass,
        frontend_url_path=PANEL_URL,
        webcomponent_name="docuhome-panel",
        sidebar_title=NAME,
        sidebar_icon=PANEL_ICON,
        module_url=f"{STATIC_URL}/{PANEL_JS}?v={integration.version}",
        require_admin=True,
        config={},
    )
    entry.async_on_unload(entry.add_update_listener(_async_options_updated))
    return True


async def _async_options_updated(hass: HomeAssistant, entry: DocuHomeConfigEntry) -> None:
    """Reload so schedule and listeners follow the new options."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(hass: HomeAssistant, entry: DocuHomeConfigEntry) -> bool:
    """Unload DocuHome."""
    entry.runtime_data.async_stop()
    frontend.async_remove_panel(hass, PANEL_URL)
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
