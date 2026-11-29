# Issues

The chapter **Issues** lists what is not running smoothly. Every entry answers three questions: **what** is wrong, **why**, and **what to do**.

![Issues with an explanation](../../assets/panel-auffaelligkeiten.png)

## What DocuHome checks

| Check | Why it matters | What to do |
|---|---|---|
| An integration is not running (failed to start, retrying, update failed, …) | Home Assistant could not start it properly | Reload it or sign in again under **Settings → Devices & services** |
| A device has unavailable entities | Home Assistant receives no values. Usually the device is off, out of range or its battery is empty | Check the device. If it is no longer used, delete or disable it |
| An automation or script is faulty | Its settings are invalid, so it does not run | Open and save it, Home Assistant then shows the error |
| An automation, script, scene or dashboard uses an entity that no longer exists | The entity was deleted or renamed, so this part does nothing | Enter the new entity or remove that part |

In addition there is a **hint**, which is not counted as an issue:

- **Devices without an area.** Without an area they do not appear in room views and voice commands.

## What is deliberately left out

- **Disabled** integrations and devices are not reported. You switched them off on purpose.
- **Diagnostic and config entities** are not counted when the corresponding [option](../configuration.md#do-not-count-diagnostic-and-config-entities) is on.
- **Actions on dashboard buttons** such as `light.toggle` look like entity IDs but are not reported as missing entities.
- **File names** such as `image.png` in a picture card are not mistaken for entities either.

## Get notified

The number of issues is also available as a sensor. An example automation is in [Entities and action](entities.md#example-notification-on-new-issues).
