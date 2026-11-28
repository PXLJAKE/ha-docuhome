"""Remove sensitive data from the document before it is rendered."""

from __future__ import annotations

from dataclasses import dataclass
import re

from .model import BulletList, Callout, Card, Document, Heading, Paragraph, Table

# Long random looking strings: API keys, tokens, passwords in URLs.
# Hex strings (32+) and mixed case strings with digits (24+). Entity ids and
# slugs are lower case with underscores, so they never match.
_HEX_TOKEN_RE = re.compile(r"(?<![\w.])[0-9a-fA-F]{32,}(?![\w.])")
_TOKEN_RE = re.compile(
    r"(?<![\w.\-])(?=[A-Za-z0-9\-]*\d)(?=[A-Za-z0-9\-]*[a-z])(?=[A-Za-z0-9\-]*[A-Z])[A-Za-z0-9\-]{24,}(?![\w.\-])"
)
_JWT_RE = re.compile(r"eyJ[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+\.[A-Za-z0-9_\-]+")
_URL_CRED_RE = re.compile(r"(\b[a-z][a-z0-9+.\-]*://)[^/\s:@]+:[^/\s@]+@", re.IGNORECASE)
_QUERY_SECRET_RE = re.compile(
    r"([?&](?:token|key|api_key|apikey|access_token|password|pass|secret|auth)=)[^&\s]+",
    re.IGNORECASE,
)
_IPV4_RE = re.compile(r"\b(?:(?:25[0-5]|2[0-4]\d|1?\d?\d)\.){3}(?:25[0-5]|2[0-4]\d|1?\d?\d)\b")
# Full form (8 groups) or compressed form with "::". Times like 03:30:00
# have only two colons and are never touched.
_IPV6_RE = re.compile(
    r"(?<![\w:])(?:[0-9a-f]{1,4}:){7}[0-9a-f]{1,4}(?![\w:])"
    r"|(?<![\w:])(?:[0-9a-f]{1,4}:)+:(?:[0-9a-f]{1,4}(?::[0-9a-f]{1,4})*)?(?![\w:])"
    r"|(?<![\w:])::(?:[0-9a-f]{1,4}(?::[0-9a-f]{1,4})*)(?![\w:])",
    re.IGNORECASE,
)
_MAC_RE = re.compile(r"\b(?:[0-9a-f]{2}[:-]){5}[0-9a-f]{2}\b", re.IGNORECASE)
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")

HIDDEN = "•••"


@dataclass(slots=True, frozen=True)
class RedactOptions:
    """What to hide. Tokens and passwords are always hidden."""

    ip: bool = True
    mac: bool = True
    email: bool = True


def redact_text(text: str, options: RedactOptions) -> str:
    """Return text with sensitive parts replaced."""
    if not text:
        return text
    text = _URL_CRED_RE.sub(lambda m: f"{m.group(1)}{HIDDEN}@", text)
    text = _QUERY_SECRET_RE.sub(lambda m: f"{m.group(1)}{HIDDEN}", text)
    text = _JWT_RE.sub(HIDDEN, text)
    text = _HEX_TOKEN_RE.sub(HIDDEN, text)
    text = _TOKEN_RE.sub(HIDDEN, text)
    if options.email:
        text = _EMAIL_RE.sub(HIDDEN, text)
    if options.mac:
        text = _MAC_RE.sub(HIDDEN, text)
    if options.ip:
        text = _IPV4_RE.sub(HIDDEN, text)
        text = _IPV6_RE.sub(HIDDEN, text)
    return text


def redact_document(doc: Document, options: RedactOptions) -> Document:
    """Redact every text in the document in place and return it."""
    for section in doc.sections:
        for block in section.blocks:
            if isinstance(block, (Paragraph, Callout, Heading)):
                block.text = redact_text(block.text, options)
            elif isinstance(block, BulletList):
                block.items = [redact_text(i, options) for i in block.items]
            elif isinstance(block, Table):
                block.rows = [[redact_text(c, options) for c in row] for row in block.rows]
            elif isinstance(block, Card):
                block.title = redact_text(block.title, options)
                block.text = redact_text(block.text, options)
                block.meta = redact_text(block.meta, options)
                block.rows = [(label, [redact_text(i, options) for i in items]) for label, items in block.rows]
                block.notes = [(tone, redact_text(text, options)) for tone, text in block.notes]
    return doc
