"""Render the document model as Markdown or HTML (no extra libraries)."""

from __future__ import annotations

from html import escape
import re

from .model import BulletList, Callout, Card, Document, Heading, Paragraph, Section, Stats, Table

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
        elif isinstance(block, Stats):
            lines = [f"| {_md_cell(block.headers[0])} | {_md_cell(block.headers[1])} |", "| --- | --- |"]
            lines += [f"| {_md_cell(i.label)} | {_md_cell(i.value)} |" for i in block.items]
            out.append("\n".join(lines))
        elif isinstance(block, Card):
            title = block.title
            if block.badges:
                title += " (" + ", ".join(b for b, _ in block.badges) + ")"
            out.append(f"## {title}")
            if block.text:
                out.append(block.text)
            out.extend(f"> {CALLOUT_ICON.get(tone, '')} {text}" for tone, text in block.notes)
            if block.rows:
                out.append("\n".join(f"- **{label}:** " + "; ".join(items) for label, items in block.rows))
            if block.meta:
                out.append(block.meta)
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


def _html_table(block: Table) -> str:
    cols = len(block.headers)
    # Columns that only hold numbers are right aligned.
    numeric = [bool(block.rows) and all(len(r) > i and r[i].isdigit() for r in block.rows) for i in range(cols)]
    head = "".join(
        f'<th class="dh-num">{escape(h)}</th>' if numeric[i] else f"<th>{escape(h)}</th>"
        for i, h in enumerate(block.headers)
    )
    # Wide tables turn into one small card per row on phones (see CSS).
    stack = cols >= 4
    rows = []
    for row in block.rows:
        cells = []
        for i, cell in enumerate(row):
            label = f' data-l="{escape(block.headers[i], quote=True)}"' if stack and 0 < i < cols else ""
            classes = []
            if i < cols and numeric[i]:
                classes.append("dh-num")
            if i == 0:
                classes.append("dh-first")
            tone = block.badges.get(i, {}).get(cell)
            if tone:
                content = f'<span class="dh-badge dh-b-{escape(tone)}">{_inline(cell)}</span>'
            else:
                content = _inline(cell)
                if cell in ("–", "0") and i > 0:
                    classes.append("dh-dim")
            cls = f' class="{" ".join(classes)}"' if classes else ""
            cells.append(f"<td{cls}{label}>{content}</td>")
        rows.append("<tr>" + "".join(cells) + "</tr>")
    cls = "dh-table dh-stack" if stack else "dh-table"
    return f'<div class="{cls}"><table><thead><tr>{head}</tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


def _html_stats(block: Stats) -> str:
    tiles = []
    for item in block.items:
        inner = (
            f'<span class="dh-stat-v">{escape(item.value)}</span><span class="dh-stat-l">{escape(item.label)}</span>'
        )
        cls = f"dh-stat dh-s-{escape(item.tone)}"
        if item.target:
            tiles.append(f'<a class="{cls}" href="#{escape(item.target)}">{inner}</a>')
        else:
            tiles.append(f'<div class="{cls}">{inner}</div>')
    return f'<div class="dh-stats">{"".join(tiles)}</div>'


def _html_card(block: Card) -> str:
    out = [f'<article class="dh-card dh-c-{escape(block.tone)}"><header><h4>{_inline(block.title)}</h4>']
    out.extend(f'<span class="dh-badge dh-b-{escape(tone)}">{escape(text)}</span>' for text, tone in block.badges)
    out.append("</header>")
    if block.text:
        out.append(f'<p class="dh-desc">{_inline(block.text)}</p>')
    out.extend(f'<div class="dh-callout dh-{escape(tone)}">{_inline(text)}</div>' for tone, text in block.notes)
    if block.rows:
        out.append('<dl class="dh-steps">')
        for label, items in block.rows:
            if len(items) == 1:
                body = _inline(items[0])
            else:
                body = "<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in items) + "</ul>"
            out.append(f"<dt>{escape(label)}</dt><dd>{body}</dd>")
        out.append("</dl>")
    if block.meta:
        out.append(f'<p class="dh-meta">{_inline(block.meta)}</p>')
    out.append("</article>")
    return "".join(out)


def render_html_section(section: Section) -> str:
    """One section as HTML (no page wrapper)."""
    count = f'<span class="dh-count">{section.count}</span>' if section.count is not None else ""
    out = [f'<section id="{section.key}" class="dh-section"><h2>{escape(section.title)}{count}</h2>']
    for block in section.blocks:
        if isinstance(block, Heading):
            tag = "h3" if block.level <= 2 else "h4"
            anchor = f"{section.key}-{slug(block.text)}"
            out.append(f'<{tag} id="{anchor}" class="dh-h">{_inline(block.text)}</{tag}>')
        elif isinstance(block, Paragraph):
            out.append(f"<p>{_inline(block.text)}</p>")
        elif isinstance(block, Callout):
            out.append(f'<div class="dh-callout dh-{escape(block.kind)}">{_inline(block.text)}</div>')
        elif isinstance(block, BulletList):
            items = "".join(f"<li>{_inline(i)}</li>" for i in block.items)
            out.append(f'<ul class="dh-list">{items}</ul>')
        elif isinstance(block, Stats):
            out.append(_html_stats(block))
        elif isinstance(block, Card):
            out.append(_html_card(block))
        elif isinstance(block, Table):
            out.append(_html_table(block))
    out.append("</section>")
    return "".join(out)


def render_html_body(doc: Document) -> str:
    """All sections as HTML, used by the panel and the standalone page."""
    return "".join(render_html_section(s) for s in doc.sections)


_PAGE_CSS = """
:root{--bg:#f4f6f8;--card:#fff;--text:#1b1f24;--muted:#626b76;--line:#e2e6eb;--accent:#2563eb;
--soft:#f4f6f8;color-scheme:light}
@media (prefers-color-scheme:dark){:root{--bg:#0f1216;--card:#181c22;--text:#e7e9ec;--muted:#98a2ad;
--line:#272d35;--accent:#6ea8ff;--soft:#11151a;color-scheme:dark}}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:var(--bg);color:var(--text);
font:15px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
.hero{max-width:1200px;margin:auto;padding:28px 16px 12px;display:flex;align-items:center;gap:14px}
.hero .logo{flex:none;width:44px;height:44px;border-radius:12px;background:var(--accent);display:grid;place-items:center}
.hero .logo svg{width:26px;height:26px;fill:#fff}
.hero h1{margin:0;font-size:1.55rem;line-height:1.2;letter-spacing:-.01em}
.hero p{margin:2px 0 0;color:var(--muted);font-size:.92rem}
.wrap{display:flex;gap:24px;max-width:1200px;margin:auto;padding:8px 16px 48px}
nav{flex:0 0 216px;position:sticky;top:12px;align-self:flex-start;max-height:calc(100vh - 24px);overflow:auto}
nav a{display:block;padding:7px 12px;border-radius:9px;color:var(--muted);text-decoration:none;font-size:.94rem}
nav a:hover{background:var(--card);color:var(--text)}
#q{width:100%;padding:9px 12px;margin-bottom:10px;border:1px solid var(--line);border-radius:10px;
background:var(--card);color:var(--text);font:inherit}
#q:focus{outline:2px solid var(--accent);outline-offset:-1px}
main{flex:1;min-width:0}
footer{max-width:1200px;margin:auto;padding:0 16px 32px;color:var(--muted);font-size:.85rem;text-align:center}
@media (max-width:760px){.wrap{flex-direction:column;gap:12px}nav{position:static;flex:none;width:100%;max-height:none}
nav a{display:inline-block;margin:0 4px 6px 0;padding:5px 11px;border:1px solid var(--line);border-radius:16px;
background:var(--card);font-size:.88rem}.hero h1{font-size:1.3rem}}
@media print{nav,#q{display:none}body{background:#fff}}
"""

# Shared by the standalone page and the panel. Every colour has a fallback,
# so it also works inside Home Assistant themes that set only some variables.
_BODY_CSS = """
.dh-section{--dh-ok:#1f9d55;--dh-warn:#d9822b;--dh-err:#d64545;--dh-info:#2f7de1;
background:var(--card,#fff);border:1px solid var(--line,#e2e6eb);border-radius:16px;
padding:6px 22px 20px;margin-bottom:18px;scroll-margin-top:72px}
.dh-section h2{display:flex;align-items:center;gap:10px;font-size:1.22rem;margin:16px 0 10px;letter-spacing:-.01em}
.dh-count{font-size:.78rem;font-weight:600;padding:2px 9px;border-radius:999px;color:var(--muted,#626b76);
background:var(--soft,rgba(127,127,127,.12))}
.dh-section h3.dh-h{font-size:1rem;margin:22px 0 8px;padding-bottom:6px;border-bottom:1px solid var(--line,#e2e6eb)}
.dh-section h4.dh-h{font-size:.8rem;margin:16px 0 4px;text-transform:uppercase;letter-spacing:.06em;
color:var(--muted,#626b76)}
.dh-section p{margin:8px 0}
.dh-section code{font:.86em ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;padding:1px 6px;border-radius:6px;
background:var(--soft,rgba(127,127,127,.12));word-break:break-all}
.dh-callout{padding:10px 14px;border-radius:10px;margin:10px 0;border-left:3px solid var(--dh-info);
background:color-mix(in srgb,var(--dh-info) 10%,transparent);font-size:.94rem}
.dh-warning{border-left-color:var(--dh-warn);background:color-mix(in srgb,var(--dh-warn) 12%,transparent)}
.dh-ok{border-left-color:var(--dh-ok);background:color-mix(in srgb,var(--dh-ok) 11%,transparent)}
.dh-stats{display:grid;grid-template-columns:repeat(auto-fill,minmax(128px,1fr));gap:10px;margin:14px 0 4px}
.dh-stat{display:flex;flex-direction:column;gap:2px;padding:12px 14px;border-radius:12px;text-decoration:none;
color:inherit;border:1px solid var(--line,#e2e6eb);background:var(--soft,rgba(127,127,127,.06));
transition:border-color .15s,transform .15s}
a.dh-stat:hover{border-color:var(--accent,var(--primary-color,#2563eb));transform:translateY(-1px)}
.dh-stat-v{font-size:1.7rem;font-weight:650;line-height:1.1;font-variant-numeric:tabular-nums}
.dh-stat-l{font-size:.82rem;color:var(--muted,#626b76)}
.dh-s-warning{border-color:color-mix(in srgb,var(--dh-warn) 55%,transparent);
background:color-mix(in srgb,var(--dh-warn) 11%,transparent)}
.dh-s-warning .dh-stat-v{color:var(--dh-warn)}
.dh-s-ok .dh-stat-v{color:var(--dh-ok)}
.dh-badge{display:inline-block;font-size:.76rem;font-weight:600;line-height:1.5;padding:1px 9px;border-radius:999px;
white-space:nowrap;color:var(--muted,#626b76);background:var(--soft,rgba(127,127,127,.14))}
.dh-b-ok{color:var(--dh-ok);background:color-mix(in srgb,var(--dh-ok) 14%,transparent)}
.dh-b-warning{color:var(--dh-warn);background:color-mix(in srgb,var(--dh-warn) 16%,transparent)}
.dh-b-error{color:var(--dh-err);background:color-mix(in srgb,var(--dh-err) 14%,transparent)}
.dh-card{border:1px solid var(--line,#e2e6eb);border-radius:12px;padding:12px 16px;margin:10px 0;
border-left:3px solid var(--line,#e2e6eb);break-inside:avoid}
.dh-c-warning{border-left-color:var(--dh-warn)}.dh-c-info{border-left-color:var(--dh-info)}
.dh-c-muted{opacity:.8}
.dh-card header{display:flex;flex-wrap:wrap;align-items:center;gap:8px}
.dh-card h4{margin:0;font-size:1rem;font-weight:600}
.dh-card .dh-desc{margin:4px 0 0;color:var(--muted,#626b76)}
.dh-steps{display:grid;grid-template-columns:minmax(76px,max-content) 1fr;gap:6px 12px;margin:10px 0 0}
.dh-steps dt{font-size:.76rem;font-weight:600;text-transform:uppercase;letter-spacing:.05em;
color:var(--muted,#626b76);padding-top:3px}
.dh-steps dd{margin:0}.dh-steps ul{margin:0;padding-left:18px}
.dh-meta{margin:10px 0 0!important;font-size:.84rem;color:var(--muted,#626b76)}
.dh-table{overflow-x:auto;margin:8px 0}
.dh-table table{border-collapse:collapse;width:100%;font-size:.93rem}
.dh-table th,.dh-table td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line,#e2e6eb);
vertical-align:top}
.dh-table th{font-size:.76rem;font-weight:600;text-transform:uppercase;letter-spacing:.05em;
color:var(--muted,#626b76);white-space:nowrap}
.dh-table tbody tr:last-child td{border-bottom:0}
.dh-table tbody tr:hover{background:var(--soft,rgba(127,127,127,.07))}
.dh-table .dh-num{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
.dh-table .dh-first{font-weight:500}
.dh-dim{color:var(--muted,#626b76);opacity:.7}
.dh-list{padding-left:20px;margin:8px 0}.dh-list li{margin:3px 0}
.dh-hidden{display:none!important}
@media (max-width:600px){.dh-section{padding:4px 14px 14px;border-radius:14px}
.dh-steps{grid-template-columns:1fr;gap:2px}.dh-steps dd{margin-bottom:6px}
.dh-stats{grid-template-columns:repeat(auto-fill,minmax(96px,1fr));gap:8px}.dh-stat-v{font-size:1.45rem}
.dh-stack thead{display:none}.dh-stack table,.dh-stack tbody{display:block}
.dh-stack tr{display:block;padding:10px 12px;margin:8px 0;border:1px solid var(--line,#e2e6eb);border-radius:12px}
.dh-stack td{display:flex;gap:10px;justify-content:space-between;padding:3px 0;border:0;text-align:right}
.dh-stack td.dh-first{display:block;text-align:left;font-weight:600;font-size:1rem;padding-bottom:6px}
.dh-stack td[data-l]::before{content:attr(data-l);flex:none;text-align:left;font-size:.76rem;font-weight:600;
text-transform:uppercase;letter-spacing:.05em;color:var(--muted,#626b76);padding-top:2px}
.dh-stack td.dh-dim{display:none}}
@media print{.dh-section{border:none;padding:0}.dh-stat,.dh-card{break-inside:avoid}}
"""

_SEARCH_JS = """
const SEL='.dh-table tbody tr, .dh-list li, .dh-card';
document.getElementById('q').addEventListener('input',e=>{const q=e.target.value.trim().toLowerCase();
document.querySelectorAll(SEL).forEach(el=>el.classList.toggle('dh-hidden',!!q&&!el.textContent.toLowerCase().includes(q)));
document.querySelectorAll('.dh-section').forEach(s=>{const all=s.querySelectorAll(SEL);
const vis=[...all].filter(el=>!el.classList.contains('dh-hidden'));
s.classList.toggle('dh-hidden',!!q&&all.length>0&&vis.length===0);});});
"""


_LOGO_SVG = (
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3 2.5 11h2.3L12 5.1 19.2 11h2.3z"/>'
    '<path d="M6 11.2h12V20a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1zm2.5 2.6v1.4h7v-1.4zm0 2.9v1.4h4.6v-1.4z"/></svg>'
)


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
        f'<header class="hero"><div class="logo">{_LOGO_SVG}</div><div><h1>{escape(doc.title)}</h1>'
        f"<p>{escape(doc.subtitle)} · {escape(doc.generated)}</p></div></header>"
        f'<div class="wrap"><nav><input id="q" type="search" placeholder="{placeholder}">{nav}</nav>'
        f"<main>{render_html_body(doc)}</main></div><footer>DocuHome</footer>"
        f"<script>{_SEARCH_JS}</script></body></html>\n"
    )
