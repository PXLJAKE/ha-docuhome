"""Write output files. Runs in the executor, never in the event loop.

Files are only written when their content changed. On a Raspberry Pi with an
SD card this matters: a nightly run that changes nothing writes nothing.
"""

from __future__ import annotations

import os
from pathlib import Path

from .const import ALL_SECTIONS


def write_files(base: Path, files: dict[str, str]) -> int:
    """Write files below base, return how many were actually written."""
    written = 0
    for rel, content in files.items():
        target = base / rel
        data = content.encode("utf-8")
        try:
            if target.read_bytes() == data:
                continue
        except FileNotFoundError:
            pass
        target.parent.mkdir(parents=True, exist_ok=True)
        tmp = target.with_name(f".{target.name}.tmp")
        tmp.write_bytes(data)
        os.replace(tmp, target)
        written += 1

    # Remove pages of sections the user switched off. Only our own file
    # names are touched, anything else in the folder is left alone.
    markdown = base / "markdown"
    if markdown.is_dir():
        wanted = {Path(rel).name for rel in files if rel.startswith("markdown/")}
        for key in ALL_SECTIONS:
            name = "index.md" if key == ALL_SECTIONS[0] else f"{key}.md"
            if name not in wanted and (markdown / name).exists():
                (markdown / name).unlink()
    return written
