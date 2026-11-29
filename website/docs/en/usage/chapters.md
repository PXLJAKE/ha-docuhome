# Chapters

The documentation consists of these chapters, in this order. Except for the overview, each one can be switched off in the [settings](../configuration.md#chapters).

## Overview

A short introduction, the key numbers as tiles (floors, areas, devices, entities, integrations, automations, scripts, scenes, helpers, dashboards, issues) and a note about what was hidden.

## Floors and areas

Your areas, grouped by floor, with the number of devices and entities in each. Areas without a floor are listed separately.

## Devices

All devices by area, with manufacturer and model, integration and firmware. The **"Used in"** column lists the automations, scripts, scenes and dashboards in which the device or one of its entities appears. Devices without an area and services (entries without a fixed place) get their own groups.

## Integrations

Every set-up integration with the title of its entry, the number of devices and entities and its status, for example *running*, *failed to start* or *disabled*.

## Automations

Every automation as a card with a status mark (active, turned off, faulty) and three lines in plain words:

- **When**: the triggers
- **Only if**: the conditions
- **Then**: the actions

![Automations in plain words](../../assets/panel-automationen.png)

DocuHome writes full sentences for the common building blocks. Everything else is named honestly by its type, for example as a trigger "of type …". Nothing is hidden and nothing is invented.

The card also shows your description, the mode, when the automation was last triggered and which devices and entities it affects. If an automation is based on a blueprint, the card says so.

## Scripts

The same as for automations, with the steps of the script.

## Scenes

Every scene with the entities it sets.

## Helpers

Your helpers by type (toggle, number, dropdown, text, date and time, button, counter, timer, schedule) with their current value and where they are used.

## Dashboards

Every dashboard with its path, the number of entities on its cards and the number of entities that no longer exist.

## Network

All devices for which Home Assistant knows a network address. With the default settings the addresses themselves are hidden.

## Issues

What is not running smoothly, each with a reason and a suggestion. See [Issues](issues.md).

## Changes since the last run

What was added, removed or renamed since the previous run: areas, devices, integrations, automations, scripts, helpers and dashboards. After the very first run this chapter only says that the comparison starts with the next run.
