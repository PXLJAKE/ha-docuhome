"""Runs DocuHome: collects, builds, renders and writes the documentation."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from datetime import datetime
import logging
from pathlib import Path
import time
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import EVENT_HOMEASSISTANT_STARTED
from homeassistant.core import CALLBACK_TYPE, CoreState, Event, HomeAssistant, callback
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.event import async_call_later, async_track_time_change
from homeassistant.helpers.storage import Store
from homeassistant.util import dt as dt_util

from .builder import BuildOptions, Problem, build_document
from .collector import async_collect
from .const import (
    ALL_SECTIONS,
    AUTO_UPDATE_DELAY,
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
    DEFAULT_AUTO_UPDATE,
    DEFAULT_HIDE_DIAGNOSTIC,
    DEFAULT_REDACT_EMAIL,
    DEFAULT_REDACT_IP,
    DEFAULT_REDACT_MAC,
    DEFAULT_SCHEDULE,
    DEFAULT_TIME,
    DEFAULT_WRITE_FILES,
    OUTPUT_DIR,
    SCHEDULE_DAILY,
    SCHEDULE_MONTHLY,
    SCHEDULE_OFF,
    SCHEDULE_WEEKLY,
    SELECTABLE_SECTIONS,
    SIGNAL_UPDATED,
    STORAGE_KEY,
    STORAGE_VERSION,
)
from .redact import RedactOptions, redact_document
from .render import (
    render_html_body,
    render_html_page,
    render_markdown,
    render_markdown_section,
    render_mkdocs_yml,
)
from .writer import write_files

_LOGGER = logging.getLogger(__name__)

STARTUP_DELAY = 120

# Events that mean "the setup changed". We wait AUTO_UPDATE_DELAY after the
# first one, so many changes in a row cause only one rebuild.
WATCHED_EVENTS = (
    "device_registry_updated",
    "entity_registry_updated",
    "area_registry_updated",
    "floor_registry_updated",
    "automation_reloaded",
    "script_reloaded",
    "lovelace_updated",
)

REASONS = {
    "de": {
        "manual": "Von Hand gestartet",
        "first": "Erste Doku nach dem Einrichten",
        "startup": "Nach dem Start von Home Assistant",
        "schedule": "Nach Zeitplan",
        "change": "Weil sich im Setup etwas geändert hat (Gerät, Bereich, Automation oder Dashboard)",
        "options": "Weil die Einstellungen von DocuHome geändert wurden",
    },
    "en": {
        "manual": "Started by hand",
        "first": "First documentation after setup",
        "startup": "After Home Assistant started",
        "schedule": "On schedule",
        "change": "Because the setup changed (device, area, automation or dashboard)",
        "options": "Because the DocuHome settings changed",
    },
}


def default_language(hass: HomeAssistant) -> str:
    """German for German speaking installs, otherwise English."""
    return "de" if (hass.config.language or "").startswith("de") else "en"


def default_options(hass: HomeAssistant) -> dict[str, Any]:
    """Sensible defaults: everyone gets a useful result without changing anything."""
    return {
        CONF_LANGUAGE: default_language(hass),
        CONF_SCHEDULE: DEFAULT_SCHEDULE,
        CONF_TIME: DEFAULT_TIME,
        CONF_AUTO_UPDATE: DEFAULT_AUTO_UPDATE,
        CONF_SECTIONS: list(SELECTABLE_SECTIONS),
        CONF_REDACT_IP: DEFAULT_REDACT_IP,
        CONF_REDACT_MAC: DEFAULT_REDACT_MAC,
        CONF_REDACT_EMAIL: DEFAULT_REDACT_EMAIL,
        CONF_HIDE_DIAGNOSTIC: DEFAULT_HIDE_DIAGNOSTIC,
        CONF_WRITE_FILES: DEFAULT_WRITE_FILES,
    }


@dataclass(slots=True)
class RunResult:
    """Result of the last run, kept in memory for panel and sensors."""

    generated: datetime
    reason: str
    duration_ms: int
    files_written: int
    counts: dict[str, int]
    problems: list[Problem]
    changes: list[str]
    title: str
    sections: list[dict[str, str]]
    html_body: str
    markdown: str
    html_page: str
    output_dir: str | None
    errors: list[str] = field(default_factory=list)


class DocuHomeManager:
    """Owns schedule, listeners and the last result."""

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        """Initialize."""
        self.hass = hass
        self.entry = entry
        self.result: RunResult | None = None
        self._store: Store[dict[str, Any]] = Store(hass, STORAGE_VERSION, STORAGE_KEY)
        self._previous: dict[str, Any] | None = None
        self._lock = asyncio.Lock()
        self._unsubs: list[CALLBACK_TYPE] = []
        self._pending: CALLBACK_TYPE | None = None
        self._unsub_started: CALLBACK_TYPE | None = None

    @property
    def options(self) -> dict[str, Any]:
        """Defaults, overridden by what the user chose."""
        return {**default_options(self.hass), **self.entry.data, **self.entry.options}

    @property
    def output_dir(self) -> Path:
        """Folder in the config directory (not public like /www)."""
        return Path(self.hass.config.path(OUTPUT_DIR))

    # Lifecycle -----------------------------------------------------------
    async def async_start(self) -> None:
        """Load the stored state and set up schedule and listeners."""
        stored = await self._store.async_load()
        self._previous = (stored or {}).get("summary")
        opts = self.options

        if opts[CONF_SCHEDULE] != SCHEDULE_OFF:
            hour, minute, *_ = (int(x) for x in [*str(opts[CONF_TIME]).split(":"), "0"])
            self._unsubs.append(async_track_time_change(self.hass, self._on_time, hour=hour, minute=minute, second=0))

        if self.hass.state is CoreState.running:
            # Running already means: just added or settings changed.
            self._schedule_run("options" if stored else "first", 5)
        else:
            self._unsub_started = self.hass.bus.async_listen_once(EVENT_HOMEASSISTANT_STARTED, self._on_started)

        if opts[CONF_AUTO_UPDATE]:
            for event in WATCHED_EVENTS:
                self._unsubs.append(self.hass.bus.async_listen(event, self._on_change))

    @callback
    def async_stop(self) -> None:
        """Remove all listeners and timers."""
        for unsub in self._unsubs:
            unsub()
        self._unsubs.clear()
        if self._unsub_started:
            self._unsub_started()
            self._unsub_started = None
        if self._pending:
            self._pending()
            self._pending = None

    @callback
    def _on_started(self, _event: Event) -> None:
        # The one-time listener removed itself, so there is nothing to unsubscribe.
        self._unsub_started = None
        self._schedule_run("startup", STARTUP_DELAY)

    @callback
    def async_request_first_run(self) -> None:
        """Somebody is waiting for the first document (panel is open): build it now."""
        if self.result is None and not self._lock.locked():
            self._schedule_run("startup", 0)

    @callback
    def _on_time(self, now: datetime) -> None:
        schedule = self.options[CONF_SCHEDULE]
        if (
            schedule == SCHEDULE_DAILY
            or (schedule == SCHEDULE_WEEKLY and now.weekday() == 0)
            or (schedule == SCHEDULE_MONTHLY and now.day == 1)
        ):
            self.hass.async_create_task(self.async_generate("schedule"), eager_start=False)

    @callback
    def _on_change(self, event: Event) -> None:
        if self._pending is None:
            self._schedule_run("change", AUTO_UPDATE_DELAY)

    @callback
    def _schedule_run(self, reason: str, delay: float) -> None:
        if self._pending:
            self._pending()

        @callback
        def _run(_now: datetime) -> None:
            self._pending = None
            self.hass.async_create_task(self.async_generate(reason), eager_start=False)

        self._pending = async_call_later(self.hass, delay, _run)

    # The actual work -----------------------------------------------------
    async def async_generate(self, reason: str = "manual") -> RunResult:
        """Build the documentation now."""
        async with self._lock:
            started = time.monotonic()
            opts = self.options
            language = opts[CONF_LANGUAGE]
            redact = RedactOptions(ip=opts[CONF_REDACT_IP], mac=opts[CONF_REDACT_MAC], email=opts[CONF_REDACT_EMAIL])
            labels_t = {
                "de": ("IP-Adressen", "MAC-Adressen", "E-Mail-Adressen"),
                "en": ("IP addresses", "MAC addresses", "email addresses"),
            }.get(language, ("IP addresses", "MAC addresses", "email addresses"))
            labels = [lbl for lbl, on in zip(labels_t, (redact.ip, redact.mac, redact.email), strict=True) if on]
            now = dt_util.now()

            snapshot = await async_collect(self.hass)
            build = build_document(
                snapshot,
                BuildOptions(
                    language=language,
                    sections=[s for s in opts[CONF_SECTIONS] if s in ALL_SECTIONS],
                    hide_diagnostic=opts[CONF_HIDE_DIAGNOSTIC],
                    redacted_labels=labels,
                    generated=now.strftime("%d.%m.%Y %H:%M" if language == "de" else "%Y-%m-%d %H:%M"),
                ),
                self._previous,
            )
            doc = redact_document(build.document, redact)

            files: dict[str, str] = {}
            nav: list[tuple[str, str]] = []
            for section in doc.sections:
                name = "index.md" if section.key == ALL_SECTIONS[0] else f"{section.key}.md"
                files[f"markdown/{name}"] = render_markdown_section(doc, section)
                nav.append((name, section.title))
            markdown = render_markdown(doc)
            html_page = render_html_page(doc)
            files["docuhome.md"] = markdown
            files["docuhome.html"] = html_page
            files["mkdocs.yml"] = render_mkdocs_yml(doc, nav)

            errors: list[str] = []
            written = 0
            if opts[CONF_WRITE_FILES]:
                try:
                    written = await self.hass.async_add_executor_job(write_files, self.output_dir, files)
                except OSError as err:
                    _LOGGER.warning("DocuHome could not write to %s: %s", self.output_dir, err)
                    errors.append(str(err))

            if build.summary != self._previous:
                self._previous = build.summary
                await self._store.async_save({"summary": build.summary})

            self.result = RunResult(
                generated=now,
                reason=REASONS.get(language, REASONS["en"]).get(reason, reason),
                duration_ms=int((time.monotonic() - started) * 1000),
                files_written=written,
                counts=build.counts,
                problems=build.problems,
                changes=build.changes,
                title=doc.title,
                sections=[{"key": s.key, "title": s.title} for s in doc.sections],
                html_body=render_html_body(doc),
                markdown=markdown,
                html_page=html_page,
                output_dir=str(self.output_dir) if opts[CONF_WRITE_FILES] else None,
                errors=errors,
            )
            _LOGGER.debug(
                "DocuHome run (%s) took %s ms, %s file(s) written",
                reason,
                self.result.duration_ms,
                written,
            )
            async_dispatcher_send(self.hass, f"{SIGNAL_UPDATED}_{self.entry.entry_id}")
            return self.result
