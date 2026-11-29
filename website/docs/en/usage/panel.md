# The panel

After setup, **DocuHome** appears in the sidebar of Home Assistant. Only administrators see it.

![The DocuHome panel](../../assets/panel.png)

## What the panel shows

- **Status line** at the top: when the documentation was built, *why* it was built (by hand, on schedule, after a change, after a start), how long the run took and whether files were written.
- **Search field**: type any word. Table rows, list entries and cards that do not match are hidden, and so are chapters with nothing left to show.
- **Chapter buttons**: jump straight to a chapter.
- **Tiles in the overview**: the key numbers of your setup. A tile takes you to its chapter.

## Buttons in the header

| Button | What it does |
|---|---|
| **Rebuild now** | builds the documentation immediately |
| **HTML** | downloads the documentation as a single HTML page that works offline |
| **Markdown** | downloads everything as one Markdown file |

## Light and dark

The panel uses the colours of your Home Assistant theme and follows light and dark mode. The downloaded HTML page follows the setting of the device it is opened on.

## On the phone

Wide tables turn into stacked cards on narrow screens, so you do not have to scroll sideways.
