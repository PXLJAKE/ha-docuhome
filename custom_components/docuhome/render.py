"""Render the document model as Markdown or HTML (no extra libraries)."""

from __future__ import annotations

from html import escape
import re

from .model import BulletList, Callout, Document, Heading, Paragraph, Section, Table

_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
_CODE_RE = re.compile(r"`([^`]+)`")
_SLUG_RE = re.compile(r"[^a-z0-9äöüß]+")

CALLOUT_ICON = {"info": "ℹ️", "warning": "⚠️", "ok": "✅"}


def slug(text: str) -> str:
    """Anchor id for a heading."""
    return _SLUG_RE.sub("-", text.casefold()).strip("-") or "x"


# Markdown -----------------------------------------------------------------
def _md_cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def _md_blocks(section: Section) -> list[str]:
    out: list[str] = []
    for block in section.blocks:
        if isinstance(block, Heading):
            out.append(f"{'#' * block.level} {block.text}")
        elif isinstance(block, Paragraph):
            out.append(block.text)
        elif isinstance(block, Callout):
            out.append(f"> {CALLOUT_ICON.get(block.kind, '')} {block.text}")
        elif isinstance(block, BulletList):
            out.append("\n".join(f"- {item}" for item in block.items))
        elif isinstance(block, Table):
            lines = [
                "| " + " | ".join(_md_cell(h) for h in block.headers) + " |",
                "|" + "|".join(" --- " for _ in block.headers) + "|",
            ]
            lines += ["| " + " | ".join(_md_cell(c) for c in row) + " |" for row in block.rows]
            out.append("\n".join(lines))
    return out


def render_markdown_section(doc: Document, section: Section) -> str:
    """One section as a Markdown page (used for the MkDocs folder)."""
    return "\n\n".join([f"# {section.title}", *_md_blocks(section)]) + "\n"


def render_markdown(doc: Document) -> str:
    """The whole document as one Markdown file."""
    parts = [f"# {doc.title}", f"_{doc.subtitle} · {doc.generated}_"]
    for section in doc.sections:
        parts.append(f"## {section.title}")
        for block in _md_blocks(section):
            # Shift headings one level down inside the single file.
            if block.startswith("#"):
                block = "#" + block
            parts.append(block)
    return "\n\n".join(parts) + "\n"


def render_mkdocs_yml(doc: Document, files: list[tuple[str, str]]) -> str:
    """A ready mkdocs.yml, so `mkdocs build` works without any setup."""
    nav = "\n".join(f"  - {_yaml_str(title)}: {name}" for name, title in files)
    return (
        f"site_name: {_yaml_str(doc.title)}\n"
        "docs_dir: markdown\n"
        "theme:\n"
        "  name: material\n"
        f"  language: {doc.language}\n"
        "  palette:\n"
        '    - media: "(prefers-color-scheme: light)"\n'
        "      scheme: default\n"
        "      toggle: {icon: material/weather-night, name: Dark}\n"
        '    - media: "(prefers-color-scheme: dark)"\n'
        "      scheme: slate\n"
        "      toggle: {icon: material/weather-sunny, name: Light}\n"
        "plugins:\n"
        "  - search\n"
        f"nav:\n{nav}\n"
    )


def _yaml_str(text: str) -> str:
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


# HTML ---------------------------------------------------------------------
def _inline(text: str) -> str:
    html = escape(text, quote=False)
    html = _CODE_RE.sub(r"<code>\1</code>", html)
    return _BOLD_RE.sub(r"<strong>\1</strong>", html)


def render_html_section(section: Section) -> str:
    """One section as HTML (no page wrapper)."""
    out = [f'<section id="{section.key}" class="dh-section"><h2>{escape(section.title)}</h2>']
    for block in section.blocks:
        if isinstance(block, Heading):
            tag = "h3" if block.level <= 2 else "h4"
            anchor = f"{section.key}-{slug(block.text)}"
            out.append(f'<{tag} id="{anchor}">{_inline(block.text)}</{tag}>')
        elif isinstance(block, Paragraph):
            out.append(f"<p>{_inline(block.text)}</p>")
        elif isinstance(block, Callout):
            out.append(f'<div class="dh-callout dh-{escape(block.kind)}">{_inline(block.text)}</div>')
        elif isinstance(block, BulletList):
            items = "".join(f"<li>{_inline(i)}</li>" for i in block.items)
            out.append(f"<ul>{items}</ul>")
        elif isinstance(block, Table):
            head = "".join(f"<th>{escape(h)}</th>" for h in block.headers)
            rows = "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in row) + "</tr>" for row in block.rows)
            out.append(
                f'<div class="dh-table"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
            )
    out.append("</section>")
    return "".join(out)


def render_html_body(doc: Document) -> str:
    """All sections as HTML, used by the panel and the standalone page."""
    return "".join(render_html_section(s) for s in doc.sections)


_PAGE_CSS = """
:root{--bg:#f6f7f9;--card:#fff;--text:#1c1f24;--muted:#5f6670;--line:#e3e6ea;--accent:#2f7de1;
--info:#e8f1fd;--warning:#fff4e0;--ok:#e7f6ec;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#111418;--card:#1a1e24;--text:#e6e8eb;--muted:#9aa3ad;
--line:#2a3038;--accent:#6aa8ff;--info:#17263a;--warning:#33280f;--ok:#14301f;color-scheme:dark}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);
font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
header{padding:24px 16px 8px;max-width:1200px;margin:auto}header h1{margin:0;font-size:1.6rem}
header p{margin:4px 0 0;color:var(--muted)}
.wrap{display:flex;gap:24px;max-width:1200px;margin:auto;padding:8px 16px 48px}
nav{flex:0 0 220px;position:sticky;top:12px;align-self:flex-start}
nav a{display:block;padding:6px 10px;border-radius:8px;color:var(--text);text-decoration:none}
nav a:hover{background:var(--card)}
#q{width:100%;padding:8px 10px;margin-bottom:10px;border:1px solid var(--line);border-radius:8px;
background:var(--card);color:var(--text);font:inherit}
main{flex:1;min-width:0}
"""

_BODY_CSS = """
.dh-section{background:var(--card,#fff);border:1px solid var(--line,#e3e6ea);border-radius:14px;
padding:4px 20px 16px;margin-bottom:18px}
.dh-section h2{font-size:1.25rem;margin:16px 0 8px}.dh-section h3{font-size:1.05rem;margin:18px 0 6px}
.dh-section h4{font-size:.98rem;margin:16px 0 4px}
.dh-section code{font-size:.88em;padding:1px 5px;border-radius:5px;background:var(--bg,#f6f7f9)}
.dh-callout{padding:10px 14px;border-radius:10px;margin:10px 0}
.dh-info{background:var(--info,#e8f1fd)}.dh-warning{background:var(--warning,#fff4e0)}.dh-ok{background:var(--ok,#e7f6ec)}
.dh-table{overflow-x:auto;margin:8px 0}
table{border-collapse:collapse;width:100%;font-size:.93rem}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line,#e3e6ea);vertical-align:top}
th{color:var(--muted,#5f6670);font-weight:600;white-space:nowrap}
ul{padding-left:20px}
.dh-hidden{display:none}
@media (max-width:760px){.wrap{flex-direction:column;gap:12px}nav{position:static;flex:none;width:100%}
nav a{display:inline-block;margin:0 4px 6px 0;padding:5px 11px;border:1px solid var(--line);border-radius:16px;
background:var(--card);font-size:.9rem}}
@media print{nav,#q{display:none}.dh-section{break-inside:avoid-page;border:none}}
"""

_SEARCH_JS = """
document.getElementById('q').addEventListener('input',e=>{const q=e.target.value.toLowerCase();
document.querySelectorAll('.dh-section tr, .dh-section li, .dh-section p').forEach(el=>{
if(el.closest('thead'))return;el.classList.toggle('dh-hidden',!!q&&!el.textContent.toLowerCase().includes(q));});});
"""


def body_css() -> str:
    """CSS for the document body (shared with the panel)."""
    return _BODY_CSS


def render_html_page(doc: Document) -> str:
    """A complete, self contained HTML page (works offline, no CDN)."""
    nav = "".join(f'<a href="#{s.key}">{escape(s.title)}</a>' for s in doc.sections)
    placeholder = "Suchen…" if doc.language == "de" else "Search…"
    return (
        f'<!doctype html><html lang="{escape(doc.language)}"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f"<title>{escape(doc.title)}</title><style>{_PAGE_CSS}{_BODY_CSS}</style></head><body>"
        f"<header><h1>{escape(doc.title)}</h1><p>{escape(doc.subtitle)} · {escape(doc.generated)}</p></header>"
        f'<div class="wrap"><nav><input id="q" type="search" placeholder="{placeholder}">{nav}</nav>'
        f"<main>{render_html_body(doc)}</main></div><script>{_SEARCH_JS}</script></body></html>\n"
    )
