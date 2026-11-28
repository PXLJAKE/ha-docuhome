"""End to end: set up DocuHome on a small test home and build the document."""

from pathlib import Path

from homeassistant.core import HomeAssistant
from homeassistant.helpers import (
    area_registry as ar,
    device_registry as dr,
    entity_registry as er,
    floor_registry as fr,
)
from homeassistant.setup import async_setup_component
import pytest
from pytest_homeassistant_custom_component.common import MockConfigEntry, async_fire_time_changed

from custom_components.docuhome.const import DOMAIN


@pytest.fixture
async def home(hass: HomeAssistant, tmp_path: Path) -> HomeAssistant:
    """A tiny home: one floor, two rooms, a lamp, a broken sensor, two automations."""
    hass.config.config_dir = str(tmp_path)
    hass.config.language = "de"
    hass.config.location_name = "Testhaus"

    floor = fr.async_get(hass).async_create("Erdgeschoss", level=0)
    hall = ar.async_get(hass).async_create("Flur", floor_id=floor.floor_id)
    ar.async_get(hass).async_create("Garten")

    source = MockConfigEntry(domain="hue", title="Hue Bridge")
    source.add_to_hass(hass)
    lamp = dr.async_get(hass).async_get_or_create(
        config_entry_id=source.entry_id,
        identifiers={("hue", "lamp1")},
        connections={(dr.CONNECTION_NETWORK_MAC, "aa:bb:cc:dd:ee:ff")},
        name="Deckenlampe",
        manufacturer="Signify",
        model="LCA001",
        configuration_url="http://192.168.178.50/",
    )
    dr.async_get(hass).async_update_device(lamp.id, area_id=hall.id)
    sensor_dev = dr.async_get(hass).async_get_or_create(
        config_entry_id=source.entry_id, identifiers={("hue", "motion1")}, name="Bewegungsmelder"
    )
    ent_reg = er.async_get(hass)
    ent_reg.async_get_or_create("light", "hue", "lamp1", device_id=lamp.id, suggested_object_id="flur")
    ent_reg.async_get_or_create(
        "binary_sensor", "hue", "motion1", device_id=sensor_dev.id, suggested_object_id="flur_bewegung"
    )
    hass.states.async_set("light.flur", "off", {"friendly_name": "Flurlicht"})
    hass.states.async_set("binary_sensor.flur_bewegung", "unavailable", {"friendly_name": "Flur Bewegung"})

    assert await async_setup_component(
        hass,
        "automation",
        {
            "automation": [
                {
                    "id": "a1",
                    "alias": "Licht bei Bewegung",
                    "description": "Schaltet das Flurlicht ein, wenn sich jemand bewegt.",
                    "triggers": [{"trigger": "state", "entity_id": "binary_sensor.flur_bewegung", "to": "on"}],
                    "actions": [{"action": "light.turn_on", "target": {"entity_id": "light.flur"}}],
                },
                {
                    "id": "a2",
                    "alias": "Alter Sensor",
                    "triggers": [{"trigger": "state", "entity_id": "sensor.gibt_es_nicht", "to": "on"}],
                    "actions": [{"delay": 5}],
                },
            ]
        },
    )
    assert await async_setup_component(hass, "input_boolean", {"input_boolean": {"urlaub": {"name": "Urlaubsmodus"}}})
    assert await async_setup_component(
        hass,
        "script",
        {
            "script": {
                "gute_nacht": {
                    "alias": "Gute Nacht",
                    "sequence": [
                        {"action": "light.turn_off", "target": {"entity_id": "light.flur"}},
                        {"action": "input_boolean.turn_on", "target": {"entity_id": "input_boolean.urlaub"}},
                    ],
                }
            }
        },
    )
    assert await async_setup_component(hass, "lovelace", {})
    await hass.async_block_till_done()
    await (
        hass.data["lovelace"]
        .dashboards[None]
        .async_save(
            {
                "title": "Zuhause",
                "views": [
                    {
                        "cards": [
                            {"type": "tile", "entity": "light.flur"},
                            {"type": "entities", "entities": ["input_boolean.urlaub", "sensor.weg_damit"]},
                            {"type": "picture", "image": "/local/image.png"},
                            {
                                "type": "button",
                                "tap_action": {"action": "perform-action", "perform_action": "light.toggle"},
                                "hold_action": {"action": "call-service", "service": "input_boolean.toggle"},
                            },
                        ]
                    }
                ],
            }
        )
    )
    await hass.async_block_till_done()
    return hass


async def _setup(hass: HomeAssistant, **options) -> MockConfigEntry:
    entry = MockConfigEntry(domain=DOMAIN, title="DocuHome", options=options)
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()
    return entry


async def test_generate_document(home: HomeAssistant, hass_ws_client) -> None:
    """The service builds the document, writes files and fills the sensors."""
    hass = home
    await _setup(hass)

    response = await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    assert response["problems"] >= 2
    assert response["files_written"] > 0

    out = Path(hass.config.path("docuhome"))
    page = (out / "docuhome.html").read_text(encoding="utf-8")
    md = (out / "docuhome.md").read_text(encoding="utf-8")
    assert (out / "mkdocs.yml").exists()
    assert (out / "markdown" / "index.md").exists()
    assert (out / "markdown" / "automations.md").exists()

    # Actions on a dashboard button are not mistaken for deleted entities.
    assert "sensor.weg_damit" in md
    assert "light.toggle" not in md and "input_boolean.toggle" not in md

    # Content in plain words.
    assert "Dokumentation: Testhaus" in page
    assert "Erdgeschoss" in md and "Flur" in md
    assert "Deckenlampe" in md and "Signify · LCA001" in md
    assert "Schaltet das Flurlicht ein" in md
    assert "**Wann:** **Flur Bewegung** wechselt zu „on“" in md
    assert "Aktion „light.turn_on“ für **Flurlicht**" in md
    # Where used: the lamp is used by the automation.
    assert "Automation Licht bei Bewegung" in md
    # Issues with explanation.
    assert "`sensor.gibt_es_nicht`" in md
    assert "Bewegungsmelder: 1 Entität(en) nicht verfügbar" in md
    assert "ohne Bereich" in md
    # Scripts, helpers and dashboards.
    assert "**Ablauf:** Aktion „light.turn_off“ für **Flurlicht**" in md
    assert "| Urlaubsmodus | Schalter | off | Dashboard Zuhause, Skript Gute Nacht |" in md
    assert "Dashboard „Zuhause“ nutzt `sensor.weg_damit`" in md
    assert "image.png`" not in md
    # Addresses are hidden by default.
    assert "192.168.178.50" not in md and "aa:bb:cc:dd:ee:ff" not in md
    assert "•••" in md

    problems = hass.states.get("sensor.docuhome_auffalligkeiten")
    assert problems is not None and int(problems.state) >= 2
    assert problems.attributes["items"][0]["why"]
    assert hass.states.get("sensor.docuhome_zuletzt_erstellt").attributes["reason"] == "Von Hand gestartet"

    client = await hass_ws_client(hass)
    await client.send_json_auto_id({"type": "docuhome/document"})
    msg = await client.receive_json()
    assert msg["success"] and msg["result"]["ready"]
    assert "<section" in msg["result"]["html"]
    await client.send_json_auto_id({"type": "docuhome/download", "format": "markdown"})
    msg = await client.receive_json()
    assert msg["result"]["filename"] == "docuhome.md"


async def test_unchanged_run_writes_nothing_and_reports_changes(home: HomeAssistant) -> None:
    """A second run without changes writes no files; a new area shows up as change."""
    hass = home
    await _setup(hass)
    first = await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    assert first["files_written"] > 0

    ar.async_get(hass).async_create("Keller")
    await hass.async_block_till_done()
    second = await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    assert second["changes"] == 1
    md = Path(hass.config.path("docuhome", "docuhome.md")).read_text(encoding="utf-8")
    assert "Neu: Bereich **Keller**" in md

    await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    third = await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    assert third["files_written"] == 0


async def test_options_language_sections_and_redaction(home: HomeAssistant) -> None:
    """English, only some chapters, addresses visible."""
    hass = home
    await _setup(hass, language="en", sections=["devices", "network"], redact_ip=False, redact_mac=False)
    await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    md = Path(hass.config.path("docuhome", "docuhome.md")).read_text(encoding="utf-8")
    assert "## Overview" in md and "## Devices" in md and "## Network" in md
    assert "## Automations" not in md
    assert "192.168.178.50" in md and "aa:bb:cc:dd:ee:ff" in md
    assert not Path(hass.config.path("docuhome", "markdown", "automations.md")).exists()


async def test_unload(home: HomeAssistant) -> None:
    """Unloading removes the panel and listeners."""
    hass = home
    entry = await _setup(hass)
    assert "docuhome" in hass.data["frontend_panels"]
    assert await hass.config_entries.async_unload(entry.entry_id)
    await hass.async_block_till_done()
    assert "docuhome" not in hass.data["frontend_panels"]


async def test_html_design_blocks(home: HomeAssistant) -> None:
    """The HTML shows key figures as tiles, automations as cards and states as badges."""
    hass = home
    await _setup(hass)
    await hass.services.async_call(DOMAIN, "generate", {}, blocking=True, return_response=True)
    page = Path(hass.config.path("docuhome", "docuhome.html")).read_text(encoding="utf-8")
    assert '<a class="dh-stat dh-s-plain" href="#automations"><span class="dh-stat-v">2</span>' in page
    assert 'class="dh-stat dh-s-warning" href="#problems"' in page
    assert '<article class="dh-card dh-c-plain"><header><h4>Licht bei Bewegung</h4>' in page
    assert '<span class="dh-badge dh-b-ok">aktiv</span>' in page
    assert "<dt>Wann</dt><dd><strong>Flur Bewegung</strong> wechselt zu „on“</dd>" in page
    assert '<article class="dh-card dh-c-warning">' in page
    assert 'data-l="Benutzt in"' in page


async def test_panel_request_builds_first_document(home: HomeAssistant, hass_ws_client, freezer) -> None:
    """Opening the panel before the first run starts that run right away."""
    hass = home
    entry = await _setup(hass)
    manager = entry.runtime_data
    assert manager.result is None

    client = await hass_ws_client(hass)
    await client.send_json_auto_id({"type": "docuhome/document"})
    msg = await client.receive_json()
    assert msg["success"] and msg["result"]["ready"] is False

    freezer.tick(1)
    async_fire_time_changed(hass)
    await hass.async_block_till_done(wait_background_tasks=True)
    assert manager.result is not None


async def test_reload_after_start_is_clean(home: HomeAssistant, caplog) -> None:
    """Reloading must not log errors about listeners that are already gone."""
    hass = home
    entry = await _setup(hass)
    assert await hass.config_entries.async_reload(entry.entry_id)
    await hass.async_block_till_done()
    assert "Unable to remove unknown job listener" not in caplog.text
