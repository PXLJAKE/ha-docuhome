# DocuHome

**The documentation of your Home Assistant that writes itself.**

DocuHome is a custom integration for Home Assistant. It builds readable documentation of your setup: floors and areas, which devices are where, what every automation does in plain words, where an entity is used and what is currently wrong. You read it in the sidebar and also get it as Markdown, as a single HTML page and as a ready-to-build MkDocs project.

![DocuHome in the sidebar](../assets/panel.png)

*The screenshots show a German system. On an English system the documentation is in English.*

## What you get

- **Floors and areas** with the number of devices and entities per room.
- **Devices by room** with manufacturer, model, integration and firmware. The **"Used in"** column shows in which automations, scripts, scenes and dashboards a device appears.
- **Automations and scripts in plain words**, for example: *When: Hallway motion changes to "on" · Then: action "light.turn_on" for Hallway light.* Building blocks DocuHome does not know are named by their type. Nothing is made up.
- **Integrations** with their status, plus scenes, helpers, dashboards and network addresses.
- **Issues with an explanation**: what is wrong, why, and what to do about it.
- **Changes since the last run**: what was added, removed or renamed.
- **Redaction**: passwords, tokens and keys are always hidden. IP, MAC and email addresses are hidden by default.

![Automations in plain words](../assets/panel-automationen.png)

## Who it is for

DocuHome works on every installation type of Home Assistant, because it is an integration and not an add-on. It needs no extra Python packages and makes no connections to the outside, so it also fits small hardware such as a Raspberry Pi. The reasons are explained in [When DocuHome runs](schedule.md).

## How it differs from similar projects

- [layvo Doku](https://github.com/markus321/ha-doc-addon) creates a PDF. It is an add-on and therefore only runs on Home Assistant OS or Supervised.
- [Device Inventory](https://github.com/AlphaLima/ha-device-inventory) and [Entity Inventory](https://github.com/AlphaLima/ha-entity-inventory) are inventory lists.
- DocuHome is a HACS integration for every installation type. Its focus is plain words, "Used in", redaction and Markdown.

## Next steps

1. [Install DocuHome](installation.md)
2. [Look at the settings](configuration.md)
3. [Get to know the panel](usage/panel.md)
