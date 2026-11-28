# DocuHome

[![HACS Custom](https://img.shields.io/badge/HACS-Custom-41BDF5.svg)](https://hacs.xyz/)
[![Release](https://img.shields.io/github/v/release/PXLJAKE/ha-docuhome)](https://github.com/PXLJAKE/ha-docuhome/releases)
[![Validate](https://github.com/PXLJAKE/ha-docuhome/actions/workflows/validate.yml/badge.svg)](https://github.com/PXLJAKE/ha-docuhome/actions/workflows/validate.yml)
[![Tests](https://github.com/PXLJAKE/ha-docuhome/actions/workflows/tests.yml/badge.svg)](https://github.com/PXLJAKE/ha-docuhome/actions/workflows/tests.yml)

<img src="custom_components/docuhome/brand/icon.png" width="96" align="right" alt="DocuHome">

**Die Doku für dein Home Assistant, die sich selbst schreibt.**
DocuHome erstellt automatisch eine verständliche Dokumentation deines Setups: Etagen und Räume, welche Geräte wo stehen, was jede Automation in Klartext macht, wo eine Entität benutzt wird und was gerade nicht stimmt. Du siehst sie in der Seitenleiste und bekommst sie zusätzlich als Markdown, als einzelne HTML-Seite und als fertiges MkDocs-Projekt.

*English below.*

![DocuHome in der Seitenleiste](docs/panel.png)

## Was DocuHome kann

- **Etagen und Bereiche**, mit der Anzahl der Geräte und Entitäten pro Raum.
- **Geräte nach Raum**, mit Hersteller, Modell, Integration und Firmware. Die Spalte **„Benutzt in“** zeigt, in welchen Automationen, Skripten, Szenen und Dashboards ein Gerät vorkommt.
- **Automationen und Skripte in Klartext**, zum Beispiel: *Wann: Flur Bewegung wechselt zu „on“ · Dann: Aktion „light.turn_on“ für Flurlicht.* Unbekannte Bausteine werden mit ihrem Typ benannt, DocuHome erfindet nichts dazu.
- **Integrationen** mit Status, Szenen, Helfern, Dashboards und Netzwerk-Adressen.
- **Auffälligkeiten mit Erklärung**, also jeweils *was*, *warum* und *was tun*. Das betrifft Integrationen, die nicht starten, Geräte, die nicht erreichbar sind, Automationen, Skripte, Szenen und Dashboards, die auf gelöschte Entitäten zeigen, und Geräte ohne Raum.
- **Änderungen seit dem letzten Lauf**, also neue, entfernte und umbenannte Bereiche, Geräte, Automationen und Ähnliches.
- **Schwärzen**: Passwörter, Tokens und Schlüssel werden immer ausgeblendet. IP-, MAC- und E-Mail-Adressen sind standardmäßig ausgeblendet, damit du die Doku gefahrlos teilen kannst.

![Automationen in Klartext](docs/panel-automationen.png)

![Auffälligkeiten mit Erklärung](docs/panel-auffaelligkeiten.png)

## Sparsam und sicher (auch auf dem Raspberry Pi)

- **Keine Abfragen im Hintergrund.** DocuHome liest nur, was Home Assistant ohnehin im Speicher hat. Wie lange ein Lauf gedauert hat, steht im Panel.
- **Ereignisgesteuert.** Nach einer Änderung an Geräten, Bereichen, Automationen oder Dashboards wartet DocuHome 15 Minuten und erstellt die Doku dann einmal neu, auch wenn du zehn Dinge hintereinander änderst. Zusätzlich läuft es nach Zeitplan (Standard: montags 03:30).
- **Schont die SD-Karte.** Eine Datei wird nur geschrieben, wenn sich ihr Inhalt geändert hat.
- **Nicht öffentlich.** Die Dateien liegen in `/config/docuhome/` und nicht in `/www`. Die Seitenleiste lädt die Doku über die angemeldete Verbindung, und nur Admins sehen sie.
- **Keine Abhängigkeiten.** Es gibt keine Python-Pakete, keine CDN-Dateien und keine Verbindungen nach außen.

## Installation über HACS

Am schnellsten geht es mit diesem Knopf (öffnet DocuHome direkt in deinem HACS):

[![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=PXLJAKE&repository=ha-docuhome&category=integration)

Oder von Hand:

1. HACS öffnen, oben rechts **⋮ → Benutzerdefinierte Repositories**.
2. `https://github.com/PXLJAKE/ha-docuhome` als Typ **Integration** hinzufügen.
3. **DocuHome** installieren und Home Assistant neu starten.
4. **Einstellungen → Geräte & Dienste → Integration hinzufügen → DocuHome**. Die Standardwerte passen für die meisten Installationen, also einfach auf **Absenden** klicken.

Nach etwa zwei Minuten erscheint **DocuHome** in der Seitenleiste.

## Einstellungen

Alles lässt sich später über **Einstellungen → Geräte & Dienste → DocuHome → Konfigurieren** ändern. Jede Option hat im Dialog einen Hilfetext.

| Option | Standard | Wofür |
|---|---|---|
| Sprache der Doku | Sprache deines HA | Deutsch oder Englisch |
| Wie oft neu erstellen | wöchentlich | nie, täglich, wöchentlich (montags), monatlich (am 1.) |
| Uhrzeit | 03:30 | wann der Zeitplan läuft |
| Bei Änderungen automatisch aktualisieren | an | 15 Minuten nach einer Änderung neu erstellen |
| Kapitel | alle | welche Kapitel in die Doku kommen |
| IP-, MAC-, E-Mail-Adressen ausblenden | an | für Dokus, die du teilen willst |
| Diagnose-Entitäten nicht mitzählen | an | Signalstärke und Ähnliches blähen sonst die Zahlen auf |
| Dateien speichern | an | Markdown, HTML und MkDocs in `/config/docuhome/` |

## Was du bekommst

| Wo | Was |
|---|---|
| Seitenleiste **DocuHome** | die Doku mit Suche, Sprung zu Kapiteln, Knopf „Jetzt neu erstellen“ und Download als HTML oder Markdown |
| `/config/docuhome/docuhome.html` | eine einzelne Seite, die offline funktioniert, hell und dunkel, zum Drucken oder Weitergeben |
| `/config/docuhome/docuhome.md` | alles in einer Markdown-Datei, gut für Git |
| `/config/docuhome/markdown/` + `mkdocs.yml` | ein fertiges MkDocs-Material-Projekt: `mkdocs build` im Ordner ausführen |
| `button.docuhome_doku_jetzt_erstellen`¹ | erstellt die Doku sofort |
| `sensor.docuhome_auffalligkeiten` | Anzahl der Auffälligkeiten. Das Attribut `items` enthält jeweils *was*, *warum* und *was tun* |
| `sensor.docuhome_anderungen` | Anzahl der Änderungen seit dem letzten Lauf |
| `sensor.docuhome_zuletzt_erstellt` | Zeitpunkt des letzten Laufs. Das Attribut `reason` sagt, *warum* er lief |
| Aktion `docuhome.generate` | erstellt die Doku und gibt die Zahlen zurück |

¹ Die Entitäts-IDs richten sich nach der Sprache deines Home Assistant. Auf Englisch heißen sie zum Beispiel `sensor.docuhome_issues`.

Beispiel: Du bekommst eine Benachrichtigung, sobald es neue Auffälligkeiten gibt.

```yaml
triggers:
  - trigger: state
    entity_id: sensor.docuhome_auffalligkeiten
conditions:
  - condition: template
    value_template: >
      {{ trigger.from_state is not none and
         trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}
actions:
  - action: notify.notify
    data:
      message: "DocuHome hat {{ states('sensor.docuhome_auffalligkeiten') }} Auffälligkeiten gefunden."
```

## Häufige Fragen

**Warum steht bei einer Automation nur der Name?**
Automationen in YAML ohne `id:` gibt Home Assistant nicht heraus. Wenn du eine `id` ergänzt, erscheint auch der Inhalt.

**Warum fehlt „Benutzt in“ bei manchen Geräten?**
DocuHome wertet Automationen, Skripte, Szenen und Dashboards im UI-Modus aus. Vorlagen in Template-Sensoren werden nicht ausgewertet.

**Ich habe die Doku mit Adressen erzeugt und will sie teilen.**
Schalte in den Einstellungen das Ausblenden wieder ein und drücke „Jetzt neu erstellen“.

**Gibt es das nicht schon?**
[layvo Doku](https://github.com/markus321/ha-doc-addon) erstellt ein schönes PDF, ist aber ein Add-on und läuft damit nur auf HA OS oder Supervised. [Device Inventory](https://github.com/AlphaLima/ha-device-inventory) und [Entity Inventory](https://github.com/AlphaLima/ha-entity-inventory) sind gute Inventarlisten. DocuHome ist eine schlanke HACS-Integration für jede Installationsart und setzt auf Klartext, „Benutzt in“, Schwärzen und Markdown.

## Entwicklung

```bash
pip install -r requirements_test.txt
ruff check . && ruff format --check . && pytest
```

Änderungen bitte als Pull Request. Lizenz: [Apache-2.0](LICENSE).

---

## English

DocuHome automatically writes readable documentation of your Home Assistant. It covers floors and areas, devices per room with a **“used in”** column, automations and scripts **in plain words**, integrations, scenes, helpers, dashboards and network addresses. It also lists **issues with an explanation** (what, why, what to do) and **changes since the last run**. Passwords and tokens are always redacted, and IP, MAC and email addresses are redacted by default.

You get a sidebar panel (admins only), a single offline HTML page, Markdown and a ready-to-build MkDocs project in `/config/docuhome/`. DocuHome is event driven with a 15 minute debounce, plus an optional schedule. It only rewrites files whose content changed, has no dependencies and makes no network calls.

Install it via HACS (custom repository `https://github.com/PXLJAKE/ha-docuhome`, type *Integration*), restart, then add **DocuHome** under *Settings → Devices & services*.
