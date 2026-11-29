# Files

When **Save files** is on (the default), DocuHome writes the documentation to the folder `docuhome` inside your Home Assistant configuration folder, usually `/config/docuhome/`.

| File | What it is |
|---|---|
| `docuhome.html` | a single page that works offline, in light and dark, good for printing or passing on |
| `docuhome.md` | everything in one Markdown file, good for Git |
| `markdown/` | one Markdown file per chapter, `index.md` is the overview |
| `mkdocs.yml` | configuration for a MkDocs project that uses the files in `markdown/` |

## Why this folder

The folder is **not** inside `/config/www/`. Files in `www` can be opened by anyone who knows the address. The DocuHome folder is not served by Home Assistant at all. To read the files, use the download buttons in the [panel](panel.md), the File editor or Samba add-on, or your backup.

## Only changed files are written

Before writing, DocuHome compares the new content with the file on disk. If nothing changed, the file is not touched. On a Raspberry Pi with an SD card this matters, because every write wears the card a little. The panel shows how many files were written in the last run.

## Chapters you switch off

If you switch a chapter off, its page in `markdown/` is removed with the next run. DocuHome only removes its own chapter files. Other files in the folder are left alone.

## Build a website with MkDocs

The folder is a complete [MkDocs](https://www.mkdocs.org/) project with the [Material](https://squidfunk.github.io/mkdocs-material/) theme. On a computer with Python:

```bash
pip install mkdocs-material
cd docuhome
mkdocs build
```

The finished website is then in the `site` folder.

## Keep the history in Git

Because `docuhome.md` only changes when your setup changes, it is well suited for a Git repository: every commit shows what changed in your home.
