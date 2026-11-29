# Changelog

The authoritative list is [CHANGELOG.md](https://github.com/PXLJAKE/ha-docuhome/blob/main/CHANGELOG.md) in the repository, which is written in German. Releases are published on the [releases page](https://github.com/PXLJAKE/ha-docuhome/releases).

## 0.1.0 – 2026-11-28

First version.

- Automatic documentation of your Home Assistant: floors and areas, devices by room with "Used in", integrations with status, automations and scripts in plain words, scenes, helpers, dashboards, network addresses.
- Issues with an explanation (what, why, what to do) and changes since the last run.
- Redaction: passwords and keys always, IP, MAC and email addresses by default.
- Clear presentation: key numbers as clickable tiles, automations and issues as cards, coloured status marks, wide tables turn into cards on the phone.
- Sidebar panel (administrators only) with search and download as HTML or Markdown.
- Files in `/config/docuhome/`: an HTML page, Markdown and a ready-to-build MkDocs project. Unchanged files are not rewritten.
- Event driven (15 minutes after a change) plus schedule, button, sensors, action `docuhome.generate`, diagnostics.
- Setup in the UI, German and English.
