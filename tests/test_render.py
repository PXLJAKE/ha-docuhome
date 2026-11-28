"""Names from Home Assistant are escaped in the HTML output."""

from custom_components.docuhome.model import Card, Section, Stat, Stats, Table
from custom_components.docuhome.render import render_html_section


def test_html_is_escaped() -> None:
    evil = "<img src=x onerror=alert(1)>"
    section = Section(
        "devices",
        evil,
        [
            Stats([Stat(evil, evil, "devices")]),
            Card(
                evil, text=evil, badges=[(evil, "ok")], rows=[(evil, [evil, evil])], meta=evil, notes=[("info", evil)]
            ),
            Table([evil, "a", "b", "c"], [[evil, evil, evil, evil]], {1: {evil: "ok"}}),
        ],
    )
    html = render_html_section(section)
    assert "<img" not in html
    assert "&lt;img" in html
