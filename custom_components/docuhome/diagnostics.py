"""Diagnostics: only counts and settings, never names or addresses."""

from __future__ import annotations

from typing import Any

from homeassistant.core import HomeAssistant

from . import DocuHomeConfigEntry


async def async_get_config_entry_diagnostics(hass: HomeAssistant, entry: DocuHomeConfigEntry) -> dict[str, Any]:
    """Return diagnostics for a config entry."""
    manager = entry.runtime_data
    result = manager.result
    return {
        "options": dict(manager.options),
        "last_run": None
        if result is None
        else {
            "generated": result.generated.isoformat(),
            "reason": result.reason,
            "duration_ms": result.duration_ms,
            "files_written": result.files_written,
            "counts": result.counts,
            "sections": [s["key"] for s in result.sections],
            "errors": result.errors,
            "html_size": len(result.html_body),
        },
    }
