# Dateien

Ist **Dateien speichern** an (Standard), schreibt DocuHome die Doku in den Ordner `docuhome` im Konfigurationsordner deines Home Assistant, in der Regel `/config/docuhome/`.

| Datei | Was das ist |
|---|---|
| `docuhome.html` | eine einzelne Seite, die offline funktioniert, hell und dunkel, gut zum Drucken oder Weitergeben |
| `docuhome.md` | alles in einer Markdown-Datei, gut für Git |
| `markdown/` | eine Markdown-Datei pro Kapitel, `index.md` ist der Überblick |
| `mkdocs.yml` | Konfiguration für ein MkDocs-Projekt, das die Dateien in `markdown/` nutzt |

## Warum dieser Ordner

Der Ordner liegt **nicht** in `/config/www/`. Dateien in `www` kann jeder öffnen, der die Adresse kennt. Den DocuHome-Ordner liefert Home Assistant überhaupt nicht aus. An die Dateien kommst du über die Download-Knöpfe im [Panel](panel.md), über das Add-on File editor oder Samba oder über dein Backup.

## Nur geänderte Dateien werden geschrieben

Vor dem Schreiben vergleicht DocuHome den neuen Inhalt mit der Datei auf der Platte. Hat sich nichts geändert, bleibt die Datei unberührt. Auf einem Raspberry Pi mit SD-Karte ist das wichtig, weil jeder Schreibvorgang die Karte ein wenig abnutzt. Das Panel zeigt, wie viele Dateien beim letzten Lauf geschrieben wurden.

## Kapitel, die du abschaltest

Schaltest du ein Kapitel ab, wird seine Seite in `markdown/` beim nächsten Lauf entfernt. DocuHome entfernt nur seine eigenen Kapitel-Dateien. Andere Dateien im Ordner bleiben unangetastet.

## Eine Website mit MkDocs bauen

Der Ordner ist ein vollständiges [MkDocs](https://www.mkdocs.org/)-Projekt mit dem Theme [Material](https://squidfunk.github.io/mkdocs-material/). Auf einem Rechner mit Python:

```bash
pip install mkdocs-material
cd docuhome
mkdocs build
```

Die fertige Website liegt danach im Ordner `site`.

## Den Verlauf in Git aufheben

Weil sich `docuhome.md` nur ändert, wenn sich dein Setup ändert, eignet sie sich gut für ein Git-Repository: Jeder Commit zeigt, was sich in deinem Zuhause geändert hat.
