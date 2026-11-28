"""Websocket commands for the DocuHome panel (admins only)."""

from __future__ import annotations

from typing import Any

from homeassistant.components import websocket_api
from homeassistant.core import HomeAssistant, callback
import voluptuous as vol

from .const import DOMAIN
from .render import body_css


@callback
def async_register_websocket(hass: HomeAssistant) -> None:
    """Register the commands."""
    websocket_api.async_register_command(hass, ws_document)
    websocket_api.async_register_command(hass, ws_generate)
    websocket_api.async_register_command(hass, ws_download)


def _manager(hass: HomeAssistant):
    entries = hass.config_entries.async_loaded_entries(DOMAIN)
    return entries[0].runtime_data if entries else None


def _payload(manager) -> dict[str, Any]:
    result = manager.result
    if result is None:
        return {"ready": False, "language": manager.options["language"]}
    return {
        "ready": True,
        "language": manager.options["language"],
        "title": result.title,
        "generated": result.generated.isoformat(),
        "reason": result.reason,
        "duration_ms": result.duration_ms,
        "files_written": result.files_written,
        "output_dir": result.output_dir,
        "counts": result.counts,
        "sections": result.sections,
        "html": result.html_body,
        "css": body_css(),
        "errors": result.errors,
    }


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "docuhome/document"})
@callback
def ws_document(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Return the last generated document."""
    if (manager := _manager(hass)) is None:
        connection.send_error(msg["id"], "not_loaded", "DocuHome is not set up")
        return
    # Do not let the user stare at "being built" for minutes after a restart.
    manager.async_request_first_run()
    connection.send_result(msg["id"], _payload(manager))


@websocket_api.require_admin
@websocket_api.websocket_command({vol.Required("type"): "docuhome/generate"})
@websocket_api.async_response
async def ws_generate(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Build the document now and return it."""
    if (manager := _manager(hass)) is None:
        connection.send_error(msg["id"], "not_loaded", "DocuHome is not set up")
        return
    await manager.async_generate("manual")
    connection.send_result(msg["id"], _payload(manager))


@websocket_api.require_admin
@websocket_api.websocket_command(
    {vol.Required("type"): "docuhome/download", vol.Required("format"): vol.In(["html", "markdown"])}
)
@callback
def ws_download(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Return the document as a file content for download."""
    manager = _manager(hass)
    if manager is None or manager.result is None:
        connection.send_error(msg["id"], "not_ready", "No document yet")
        return
    if msg["format"] == "html":
        connection.send_result(msg["id"], {"filename": "docuhome.html", "content": manager.result.html_page})
    else:
        connection.send_result(msg["id"], {"filename": "docuhome.md", "content": manager.result.markdown})
