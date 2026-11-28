"""Constants for DocuHome."""

from __future__ import annotations

from typing import Final

DOMAIN: Final = "docuhome"
NAME: Final = "DocuHome"

# Options
CONF_LANGUAGE: Final = "language"
CONF_SCHEDULE: Final = "schedule"
CONF_TIME: Final = "time"
CONF_AUTO_UPDATE: Final = "auto_update"
CONF_SECTIONS: Final = "sections"
CONF_REDACT_IP: Final = "redact_ip"
CONF_REDACT_MAC: Final = "redact_mac"
CONF_REDACT_EMAIL: Final = "redact_email"
CONF_HIDE_DIAGNOSTIC: Final = "hide_diagnostic"
CONF_WRITE_FILES: Final = "write_files"

SCHEDULE_OFF: Final = "off"
SCHEDULE_DAILY: Final = "daily"
SCHEDULE_WEEKLY: Final = "weekly"
SCHEDULE_MONTHLY: Final = "monthly"
SCHEDULES: Final = [SCHEDULE_OFF, SCHEDULE_DAILY, SCHEDULE_WEEKLY, SCHEDULE_MONTHLY]

SECTION_OVERVIEW: Final = "overview"
SECTION_AREAS: Final = "areas"
SECTION_DEVICES: Final = "devices"
SECTION_INTEGRATIONS: Final = "integrations"
SECTION_AUTOMATIONS: Final = "automations"
SECTION_SCRIPTS: Final = "scripts"
SECTION_SCENES: Final = "scenes"
SECTION_HELPERS: Final = "helpers"
SECTION_DASHBOARDS: Final = "dashboards"
SECTION_NETWORK: Final = "network"
SECTION_PROBLEMS: Final = "problems"
SECTION_CHANGES: Final = "changes"

# Order matters: this is the order in the generated document.
ALL_SECTIONS: Final = [
    SECTION_OVERVIEW,
    SECTION_AREAS,
    SECTION_DEVICES,
    SECTION_INTEGRATIONS,
    SECTION_AUTOMATIONS,
    SECTION_SCRIPTS,
    SECTION_SCENES,
    SECTION_HELPERS,
    SECTION_DASHBOARDS,
    SECTION_NETWORK,
    SECTION_PROBLEMS,
    SECTION_CHANGES,
]
# The overview is always included, the user picks the rest.
SELECTABLE_SECTIONS: Final = ALL_SECTIONS[1:]

DEFAULT_SCHEDULE: Final = SCHEDULE_WEEKLY
DEFAULT_TIME: Final = "03:30:00"
DEFAULT_AUTO_UPDATE: Final = True
DEFAULT_REDACT_IP: Final = True
DEFAULT_REDACT_MAC: Final = True
DEFAULT_REDACT_EMAIL: Final = True
DEFAULT_HIDE_DIAGNOSTIC: Final = True
DEFAULT_WRITE_FILES: Final = True

# After a change in Home Assistant we wait this long before rebuilding,
# so that a burst of changes (e.g. renaming ten devices) causes one run.
AUTO_UPDATE_DELAY: Final = 15 * 60

OUTPUT_DIR: Final = "docuhome"
STORAGE_VERSION: Final = 1
STORAGE_KEY: Final = f"{DOMAIN}.snapshot"

PANEL_URL: Final = "docuhome"
PANEL_ICON: Final = "mdi:book-open-page-variant"
STATIC_URL: Final = "/docuhome_static"
PANEL_JS: Final = "docuhome-panel.js"

SIGNAL_UPDATED: Final = f"{DOMAIN}_updated"

HELPER_DOMAINS: Final = (
    "input_boolean",
    "input_number",
    "input_select",
    "input_text",
    "input_datetime",
    "input_button",
    "counter",
    "timer",
    "schedule",
)
