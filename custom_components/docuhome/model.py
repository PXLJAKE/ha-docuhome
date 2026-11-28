"""A tiny document model.

The collector and the section builders produce this model, the renderers turn
it into Markdown or HTML. Keeping one model means both outputs always show the
same content, and redaction only has to happen in one place.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(slots=True)
class Paragraph:
    """A paragraph of plain text."""

    text: str


@dataclass(slots=True)
class Heading:
    """A sub heading inside a section (level 2 or 3)."""

    text: str
    level: int = 2
    anchor: str | None = None


@dataclass(slots=True)
class BulletList:
    """A list of plain text items."""

    items: list[str]


@dataclass(slots=True)
class Table:
    """A table with a header row.

    badges maps a column index to {cell text: tone}; those cells are shown as
    coloured labels in HTML (tone is ok, warning, error or muted).
    """

    headers: list[str]
    rows: list[list[str]]
    badges: dict[int, dict[str, str]] = field(default_factory=dict)


@dataclass(slots=True)
class Stat:
    """One number in the overview: label, value and the section it links to."""

    label: str
    value: str
    target: str | None = None
    tone: str = "plain"


@dataclass(slots=True)
class Stats:
    """A row of key figures, shown as tiles in HTML and as a table in Markdown."""

    items: list[Stat]
    headers: tuple[str, str] = ("", "")


@dataclass(slots=True)
class Card:
    """A boxed item, e.g. one automation or one issue.

    rows are (label, [texts]); badges are (text, tone).
    """

    title: str
    text: str = ""
    badges: list[tuple[str, str]] = field(default_factory=list)
    rows: list[tuple[str, list[str]]] = field(default_factory=list)
    meta: str = ""
    tone: str = "plain"
    notes: list[tuple[str, str]] = field(default_factory=list)


@dataclass(slots=True)
class Callout:
    """A highlighted box: kind is info, warning or ok."""

    kind: str
    text: str


Block = Paragraph | Heading | BulletList | Table | Callout | Stats | Card


@dataclass(slots=True)
class Section:
    """One chapter of the document."""

    key: str
    title: str
    blocks: list[Block] = field(default_factory=list)
    count: int | None = None


@dataclass(slots=True)
class Document:
    """The whole document."""

    title: str
    subtitle: str
    generated: str
    language: str
    sections: list[Section] = field(default_factory=list)
