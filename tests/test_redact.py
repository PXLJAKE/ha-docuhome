"""Redaction keeps names readable and hides secrets."""

from custom_components.docuhome.redact import HIDDEN, RedactOptions, redact_text

ON = RedactOptions()
OFF = RedactOptions(ip=False, mac=False, email=False)


def test_ip_mac_email_hidden() -> None:
    text = "Router 192.168.178.1 fe80::1 aa:bb:cc:dd:ee:ff jake@example.com"
    out = redact_text(text, ON)
    assert "192.168" not in out
    assert "fe80" not in out
    assert "aa:bb" not in out
    assert "example.com" not in out
    assert out.count(HIDDEN) == 4


def test_options_off_keeps_addresses() -> None:
    text = "192.168.178.1 aa:bb:cc:dd:ee:ff jake@example.com"
    assert redact_text(text, OFF) == text


def test_secrets_always_hidden() -> None:
    assert "pw" not in redact_text("http://user:pw@host/", OFF)
    assert "abc" not in redact_text("http://host/x?token=abc", OFF)
    assert redact_text("key 0123456789abcdef0123456789abcdef", OFF) == f"key {HIDDEN}"
    assert redact_text("AbCdEf123456GhIjKl789012MnOp", OFF) == HIDDEN


def test_normal_text_untouched() -> None:
    for text in (
        "um 03:30:00 Uhr",
        "sensor.living_room_temperature_sensor_2_long_name",
        "Wohnzimmer Deckenlampe",
        "image.png",
        "v2026.11.1",
    ):
        assert redact_text(text, ON) == text
