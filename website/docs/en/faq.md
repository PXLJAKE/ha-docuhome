# FAQ

## Why is "Used in" empty for some devices?

DocuHome evaluates automations, scripts, scenes and dashboards. Templates inside template sensors are not evaluated, so a device that is only used there shows nothing in "Used in".

## I built the documentation with addresses and now want to share it

Switch the hiding of addresses back on in the [settings](configuration.md#hide-ip-mac-and-email-addresses). DocuHome then rebuilds the documentation. Download it again afterwards.

## Why is the entity ID different from the one in the examples?

Home Assistant derives entity IDs from the names in your language. See [Entities and action](usage/entities.md).

## Does DocuHome slow down my Raspberry Pi?

It is designed not to. It only works when something triggers a run and only reads what is already in memory. See [When DocuHome runs](schedule.md).

## Can non-admin users read the documentation?

Not in the panel. You can pass on the downloaded HTML page or the files from `/config/docuhome/`.

## Can I have the documentation in another language?

The generated documentation is available in German and English. Other languages are not available at the moment.

## Is there something like this already?

There are related projects with a different focus. See [How it differs from similar projects](index.md#how-it-differs-from-similar-projects).
