# Troubleshooting

!!! note "Open: experience from real installations"
    DocuHome is new. The causes below are derived from how the integration works, not yet from many real reports. If you run into something that is not listed, please [open an issue](https://github.com/PXLJAKE/ha-docuhome/issues).

## DocuHome is missing in the sidebar

- The panel is only shown to **administrators**.
- The integration must be set up under **Settings → Devices & services**, installing it in HACS alone is not enough. See [Installation](installation.md#set-up).
- After installing or updating in HACS, Home Assistant must be restarted.
- Reload the browser page, or restart the app, so the sidebar is loaded again.

## The panel keeps saying that the documentation is being built

The page checks again every few seconds. If the message stays, press **Rebuild now**. If an error appears, or nothing happens, look into the log under **Settings → System → Logs** and search for `docuhome`.

## No files in `/config/docuhome/`

- Check that **Save files** is on in the [settings](configuration.md#save-files).
- If the folder cannot be written, the panel shows the error message below the status line and the log contains a warning that starts with `DocuHome could not write to`.
- The status line says *unchanged, nothing rewritten* when the content did not change. That is intended, see [Files](usage/files.md#only-changed-files-are-written).

## An issue is reported that is not one

- **Unavailable right after a restart:** build the documentation again a few minutes later.
- **A device that is intentionally offline:** disable the device or the entity in Home Assistant. Disabled devices are not reported.
- **A missing entity that does exist:** please [open an issue](https://github.com/PXLJAKE/ha-docuhome/issues) and include the affected part of the automation or dashboard.

## The sensors are unavailable

They become available as soon as the first documentation has been built, at the latest about two minutes after a start of Home Assistant.

## Switch on the debug log

Add this to `configuration.yaml` and restart Home Assistant:

```yaml
logger:
  logs:
    custom_components.docuhome: debug
```

Every run then writes a line with the reason, the duration and the number of files written.

## Download diagnostics

**Settings → Devices & services → DocuHome → ⋮ → Download diagnostics**. The file contains your DocuHome settings and the numbers of the last run, but no names and no addresses. Attach it when you report a problem.
