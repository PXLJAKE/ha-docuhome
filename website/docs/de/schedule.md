# Wann DocuHome läuft

DocuHome ist so gebaut, dass es kleine Hardware schont. Diese Seite erklärt, wann es arbeitet und warum.

## Die vier Auslöser

| Auslöser | Wann | Angezeigter Grund |
|---|---|---|
| **Von Hand** | Knopf im Panel, die Knopf-Entität oder die Aktion `docuhome.generate` | Von Hand gestartet |
| **Nach einem Start** | zwei Minuten nachdem Home Assistant gestartet ist, oder sobald du das Panel öffnest | Nach dem Start von Home Assistant |
| **Nach Zeitplan** | zur gewählten Uhrzeit: täglich, wöchentlich (montags) oder monatlich (am 1.) | Nach Zeitplan |
| **Nach einer Änderung** | 15 Minuten nachdem du ein Gerät, eine Entität, einen Bereich, eine Etage, eine Automation, ein Skript oder ein Dashboard geändert hast | Weil sich im Setup etwas geändert hat |

Außerdem erstellt DocuHome die Doku einmal direkt nach dem ersten Einrichten und nachdem du seine Einstellungen geändert hast.

Der Grund des letzten Laufs steht im Panel und im Attribut `reason` des Sensors **Zuletzt erstellt**.

## Warum 15 Minuten nach einer Änderung

Wer sein Setup aufräumt, ändert oft viele Dinge hintereinander. DocuHome startet mit der ersten Änderung einen Timer von 15 Minuten und ignoriert weitere Änderungen, bis er abgelaufen ist. Zehn umbenannte Geräte ergeben so einen Lauf und nicht zehn.

Dieses Verhalten lässt sich mit der Option [Bei Änderungen automatisch aktualisieren](configuration.md#bei-anderungen-automatisch-aktualisieren) abschalten.

## Warum zwei Minuten nach einem Start

Direkt nach einem Start verbinden sich viele Integrationen noch. Ein Lauf in diesem Moment würde Geräte als nicht verfügbar melden, die eine Minute später in Ordnung sind.

## Was ein Lauf kostet

- **Es wird nichts abgefragt.** DocuHome liest nur, was Home Assistant ohnehin im Speicher hat: die Verzeichnisse für Etagen, Bereiche, Geräte und Entitäten, die aktuellen Zustände und die geladenen Automationen und Skripte. Nur die Dashboard-Konfigurationen werden so gelesen, wie Home Assistant selbst sie lädt.
- **Dazwischen läuft nichts.** Es gibt keine Schleife im Hintergrund. Zwischen zwei Läufen tut DocuHome nichts.
- **Dateien werden nur geschrieben, wenn sich ihr Inhalt geändert hat.** Siehe [Dateien](usage/files.md#nur-geanderte-dateien-werden-geschrieben).
- **Keine zusätzlichen Pakete, kein Netzwerk.** DocuHome installiert keine Python-Pakete und baut keine Verbindungen nach außen auf.

Wie lange der letzte Lauf gedauert hat, steht im Panel.
