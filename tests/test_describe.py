"""Automations are described in plain words."""

from custom_components.docuhome.describe import Describer

NAMES = {"binary_sensor.door": "Haustür", "light.hall": "Flurlicht", "sensor.temp": "Temperatur"}


def _d(lang: str = "de") -> Describer:
    return Describer(lang, lambda e: NAMES.get(e, e), lambda d: "Gerät")


def test_state_trigger_modern_and_legacy() -> None:
    d = _d()
    assert d.trigger({"trigger": "state", "entity_id": "binary_sensor.door", "to": "on"}) == "Haustür wechselt zu „on“"
    assert d.trigger({"platform": "state", "entity_id": ["binary_sensor.door"], "from": "off", "to": "on"}) == (
        "Haustür wechselt von „off“ zu „on“"
    )


def test_numeric_and_time() -> None:
    d = _d()
    assert d.trigger({"trigger": "numeric_state", "entity_id": "sensor.temp", "below": 5}) == "Temperatur fällt unter 5"
    assert d.trigger({"trigger": "time", "at": "07:00:00"}) == "um 07:00:00 Uhr"
    assert d.trigger({"trigger": "sun", "event": "sunset", "offset": "-00:30:00"}) == (
        "bei Sonnenuntergang (Versatz -00:30:00)"
    )


def test_conditions() -> None:
    d = _d()
    assert d.condition({"condition": "state", "entity_id": "light.hall", "state": "off"}) == "Flurlicht ist „off“"
    assert d.condition({"condition": "time", "after": "22:00", "weekday": ["mon", "tue"]}) == "nach 22:00 nur an Mo, Di"
    assert (
        d.condition({"condition": "numeric_state", "entity_id": "sensor.temp", "below": 5})
        == "Temperatur liegt unter 5"
    )
    assert "nicht" in d.condition({"condition": "not", "conditions": [{"condition": "template"}]})


def test_actions() -> None:
    d = _d()
    assert d.action({"action": "light.turn_on", "target": {"entity_id": "light.hall"}}) == (
        "Aktion „light.turn_on“ für Flurlicht"
    )
    assert d.action({"service": "light.turn_off", "entity_id": "light.hall"}) == "Aktion „light.turn_off“ für Flurlicht"
    assert d.action({"delay": {"minutes": 5}}) == "warte 5 min"
    assert d.action({"action": "notify.mobile_app"}).startswith("sende Benachrichtigung")
    text = d.action({"if": [{"condition": "state", "entity_id": "light.hall", "state": "on"}], "then": [{"delay": 1}]})
    assert text == "wenn Flurlicht ist „on“, dann warte 1 s"


def test_unknown_types_are_named_not_invented() -> None:
    d = _d("en")
    assert d.trigger({"trigger": "geo_location"}) == "trigger of type “geo_location”"
    assert d.condition({"condition": "trigger", "id": "x"}) == "condition of type “trigger”"
    assert d.action({"set_conversation_response": "hi"}) == "step of type “set_conversation_response”"
