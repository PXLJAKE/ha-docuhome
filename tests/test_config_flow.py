"""The setup wizard creates an entry with the chosen options."""

from homeassistant import config_entries
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType

from custom_components.docuhome.const import DOMAIN


async def test_user_flow_and_options(hass: HomeAssistant) -> None:
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    assert result["type"] is FlowResultType.FORM
    defaults = {
        "language": "de",
        "schedule": "weekly",
        "time": "03:30:00",
        "auto_update": True,
        "sections": ["devices", "automations"],
        "redact_ip": True,
        "redact_mac": True,
        "redact_email": True,
        "hide_diagnostic": True,
        "write_files": False,
    }
    result = await hass.config_entries.flow.async_configure(result["flow_id"], defaults)
    assert result["type"] is FlowResultType.CREATE_ENTRY
    entry = result["result"]
    assert entry.options["sections"] == ["devices", "automations"]
    await hass.async_block_till_done()

    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.FORM
    result = await hass.config_entries.options.async_configure(result["flow_id"], {**defaults, "schedule": "off"})
    assert result["type"] is FlowResultType.CREATE_ENTRY
    await hass.async_block_till_done()
    assert entry.options["schedule"] == "off"

    # Only one instance.
    result = await hass.config_entries.flow.async_init(DOMAIN, context={"source": config_entries.SOURCE_USER})
    assert result["type"] is FlowResultType.ABORT
