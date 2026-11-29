# Configuration

You can change every setting later under **Settings → Devices & services → DocuHome → Configure**. Each option has a help text in the dialog. After saving, DocuHome reloads and builds the documentation again a few seconds later.

## Overview

| Option | Default | What it does |
|---|---|---|
| Language of the documentation | language of your Home Assistant | German or English |
| How often to rebuild | Weekly | Never, daily, weekly (Mondays), monthly (on the 1st) |
| Time | 03:30 | when the schedule runs |
| Update automatically after changes | on | rebuild 15 minutes after a change |
| Chapters | all | which chapters are included |
| Hide IP addresses | on | replaces IP addresses with ••• |
| Hide MAC addresses | on | replaces MAC addresses with ••• |
| Hide email addresses | on | replaces email addresses with ••• |
| Do not count diagnostic and config entities | on | keeps the numbers meaningful |
| Save files (Markdown, HTML, MkDocs) | on | writes the files to `/config/docuhome/` |

## The options in detail

### Language of the documentation

Headings and explanations of the generated documentation are written in this language. German is preselected when your Home Assistant is set to German, otherwise English. The names of your devices, areas and automations are never translated.

### How often to rebuild, and at what time

The schedule is a safety net: it makes sure the documentation is rebuilt regularly even if nothing triggered it. Weekly is usually enough. Weekly means Mondays, monthly means the 1st of the month. With **Never (manual only)** there is no schedule.

Pick a time at night, when little else is happening.

### Update automatically after changes

When you change a device, an area, an automation, a script or a dashboard, DocuHome rebuilds the documentation 15 minutes later. The waiting time is intentional: if you rename ten devices in a row, this causes one run instead of ten. See [When DocuHome runs](schedule.md).

### Chapters

Choose which chapters the documentation contains. The overview is always included. What each chapter shows is described in [Chapters](usage/chapters.md).

### Hide IP, MAC and email addresses

These three switches are meant for documentation that you want to share, for example in a forum. Hidden parts are shown as `•••`. Passwords, tokens and keys are always hidden, regardless of these switches. Details are in [Privacy and security](privacy.md).

### Do not count diagnostic and config entities

Many devices bring entities such as signal strength or firmware version. Counting them would bloat the numbers per room and device. With this option on, they are left out.

### Save files

On: DocuHome writes Markdown, HTML and a MkDocs project to the `docuhome` folder of your configuration. Off: the documentation is only shown in the sidebar. See [Files](usage/files.md).
