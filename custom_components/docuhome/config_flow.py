"""UI setup for DocuHome. One page, sensible defaults, no YAML."""

from __future__ import annotations

from typing import Any

from homeassistant.config_entries import ConfigEntry, ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers.selector import (
    BooleanSelector,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
    TimeSelector,
)
import voluptuous as vol

from .const import (
    CONF_AUTO_UPDATE,
    CONF_HIDE_DIAGNOSTIC,
    CONF_LANGUAGE,
    CONF_REDACT_EMAIL,
    CONF_REDACT_IP,
    CONF_REDACT_MAC,
    CONF_SCHEDULE,
    CONF_SECTIONS,
    CONF_TIME,
    CONF_WRITE_FILES,
    DOMAIN,
    NAME,
    SCHEDULES,
    SELECTABLE_SECTIONS,
)
from .manager import default_options


def _schema(values: dict[str, Any]) -> vol.Schema:
    return vol.Schema(
        {
            vol.Required(CONF_LANGUAGE, default=values[CONF_LANGUAGE]): SelectSelector(
                SelectSelectorConfig(options=["de", "en"], translation_key=CONF_LANGUAGE)
            ),
            vol.Required(CONF_SCHEDULE, default=values[CONF_SCHEDULE]): SelectSelector(
                SelectSelectorConfig(options=SCHEDULES, translation_key=CONF_SCHEDULE, mode=SelectSelectorMode.LIST)
            ),
            vol.Required(CONF_TIME, default=values[CONF_TIME]): TimeSelector(),
            vol.Required(CONF_AUTO_UPDATE, default=values[CONF_AUTO_UPDATE]): BooleanSelector(),
            vol.Required(CONF_SECTIONS, default=values[CONF_SECTIONS]): SelectSelector(
                SelectSelectorConfig(
                    options=SELECTABLE_SECTIONS,
                    multiple=True,
                    translation_key=CONF_SECTIONS,
                    mode=SelectSelectorMode.LIST,
                )
            ),
            vol.Required(CONF_REDACT_IP, default=values[CONF_REDACT_IP]): BooleanSelector(),
            vol.Required(CONF_REDACT_MAC, default=values[CONF_REDACT_MAC]): BooleanSelector(),
            vol.Required(CONF_REDACT_EMAIL, default=values[CONF_REDACT_EMAIL]): BooleanSelector(),
            vol.Required(CONF_HIDE_DIAGNOSTIC, default=values[CONF_HIDE_DIAGNOSTIC]): BooleanSelector(),
            vol.Required(CONF_WRITE_FILES, default=values[CONF_WRITE_FILES]): BooleanSelector(),
        }
    )


class DocuHomeConfigFlow(ConfigFlow, domain=DOMAIN):
    """First setup."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Show the settings with defaults, one click is enough."""
        if user_input is not None:
            return self.async_create_entry(title=NAME, data={}, options=user_input)
        return self.async_show_form(step_id="user", data_schema=_schema(default_options(self.hass)))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Options can be changed later."""
        return DocuHomeOptionsFlow()


class DocuHomeOptionsFlow(OptionsFlow):
    """Change the settings."""

    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Same page as the first setup."""
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        values = {**default_options(self.hass), **self.config_entry.options}
        return self.async_show_form(step_id="init", data_schema=_schema(values))
