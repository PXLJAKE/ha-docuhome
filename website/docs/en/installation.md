# Installation

## Requirements

- Home Assistant **2025.3** or newer.
- [HACS](https://hacs.xyz/) is installed.
- You are signed in as an administrator. Only administrators can see the DocuHome panel.

## Install with HACS

The quickest way is this button. It opens DocuHome directly in your HACS:

[![Open in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=PXLJAKE&repository=ha-docuhome&category=integration)

Or by hand:

1. Open HACS, then **⋮ → Custom repositories** in the top right corner.
2. Add `https://github.com/PXLJAKE/ha-docuhome` with the type **Integration**.
3. Install **DocuHome** and restart Home Assistant.

!!! note "Open: HACS default catalogue"
    DocuHome is not part of the HACS default catalogue yet. Until it is, the custom repository step above is required.

## Set up

1. Go to **Settings → Devices & services → Add integration** and pick **DocuHome**.
2. A dialog with all settings opens. The defaults fit most installations, so you can simply press **Submit**. Every option is described in [Configuration](configuration.md).

DocuHome can only be set up once per Home Assistant.

## The first run

A few seconds after setup DocuHome builds the documentation for the first time. Then **DocuHome** appears in the sidebar. If the page still says that the documentation is being built, wait a moment, the page reloads by itself.

After a restart of Home Assistant, DocuHome waits two minutes before it builds. This gives your integrations time to start, so devices are not reported as unavailable only because Home Assistant is still starting. If you open the panel earlier, the documentation is built right away.

## Update

HACS shows new versions. After an update, restart Home Assistant.

## Remove

1. **Settings → Devices & services → DocuHome → ⋮ → Delete**.
2. Uninstall DocuHome in HACS and restart Home Assistant.
3. The generated files stay in `/config/docuhome/`. Delete the folder if you no longer need them.
