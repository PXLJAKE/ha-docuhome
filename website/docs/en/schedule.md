# When DocuHome runs

DocuHome is built to be gentle on small hardware. This page explains when it works and why.

## The four triggers

| Trigger | When | Shown as reason |
|---|---|---|
| **By hand** | button in the panel, the button entity or the action `docuhome.generate` | Started by hand |
| **After a start** | two minutes after Home Assistant has started, or as soon as you open the panel | After Home Assistant started |
| **On schedule** | at the time you chose: daily, weekly (Mondays) or monthly (on the 1st) | On schedule |
| **After a change** | 15 minutes after you changed a device, an entity, an area, a floor, an automation, a script or a dashboard | Because the setup changed |

In addition, DocuHome builds once right after the first setup and after you change its settings.

The reason of the last run is shown in the panel and in the attribute `reason` of the sensor **Last built**.

## Why 15 minutes after a change

If you tidy up your setup, you often change many things in a row. DocuHome starts a 15 minute timer with the first change and ignores further changes until the timer has run out. Ten renamed devices therefore cause one run, not ten.

You can switch this behaviour off with the option [Update automatically after changes](configuration.md#update-automatically-after-changes).

## Why two minutes after a start

Right after a start many integrations are still connecting. A run at that moment would report devices as unavailable that are fine a minute later.

## What a run costs

- **Nothing is polled.** DocuHome only reads what Home Assistant already holds in memory: the registries for floors, areas, devices and entities, the current states and the loaded automations and scripts. Only dashboard configurations are read the way Home Assistant itself loads them.
- **Nothing runs in between.** There is no background loop. Between two runs DocuHome does nothing.
- **Files are only written when their content changed.** See [Files](usage/files.md#only-changed-files-are-written).
- **No extra packages, no network.** DocuHome installs no Python packages and makes no connections to the outside.

How long the last run took is shown in the panel.
