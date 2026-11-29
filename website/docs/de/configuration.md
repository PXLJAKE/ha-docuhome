# Konfiguration

Jede Einstellung lässt sich später unter **Einstellungen → Geräte & Dienste → DocuHome → Konfigurieren** ändern. Jede Option hat im Dialog einen Hilfetext. Nach dem Speichern lädt DocuHome neu und erstellt die Doku wenige Sekunden später noch einmal.

## Übersicht

| Option | Standard | Wofür |
|---|---|---|
| Sprache der Doku | Sprache deines Home Assistant | Deutsch oder Englisch |
| Wie oft neu erstellen | Wöchentlich | nie, täglich, wöchentlich (montags), monatlich (am 1.) |
| Uhrzeit | 03:30 | wann der Zeitplan läuft |
| Bei Änderungen automatisch aktualisieren | an | 15 Minuten nach einer Änderung neu erstellen |
| Kapitel | alle | welche Kapitel in die Doku kommen |
| IP-Adressen ausblenden | an | ersetzt IP-Adressen durch ••• |
| MAC-Adressen ausblenden | an | ersetzt MAC-Adressen durch ••• |
| E-Mail-Adressen ausblenden | an | ersetzt E-Mail-Adressen durch ••• |
| Diagnose- und Einstellungs-Entitäten nicht mitzählen | an | hält die Zahlen aussagekräftig |
| Dateien speichern (Markdown, HTML, MkDocs) | an | schreibt die Dateien nach `/config/docuhome/` |

## Die Optionen im Einzelnen

### Sprache der Doku

Überschriften und Erklärungen der erzeugten Doku werden in dieser Sprache geschrieben. Deutsch ist vorausgewählt, wenn dein Home Assistant auf Deutsch steht, sonst Englisch. Die Namen deiner Geräte, Bereiche und Automationen werden nie übersetzt.

### Wie oft neu erstellen, und um welche Uhrzeit

Der Zeitplan ist ein Sicherheitsnetz: Er sorgt dafür, dass die Doku regelmäßig neu erstellt wird, auch wenn nichts sie ausgelöst hat. Wöchentlich reicht meistens. Wöchentlich bedeutet montags, monatlich bedeutet am 1. des Monats. Mit **Nie (nur von Hand)** gibt es keinen Zeitplan.

Wähle eine Uhrzeit in der Nacht, wenn sonst wenig los ist.

### Bei Änderungen automatisch aktualisieren

Änderst du ein Gerät, einen Bereich, eine Automation, ein Skript oder ein Dashboard, erstellt DocuHome die Doku 15 Minuten später neu. Die Wartezeit ist Absicht: Benennst du zehn Geräte hintereinander um, gibt das einen Lauf statt zehn. Siehe [Wann DocuHome läuft](schedule.md).

### Kapitel

Wähle, welche Kapitel die Doku enthält. Der Überblick ist immer dabei. Was jedes Kapitel zeigt, steht unter [Kapitel der Doku](usage/chapters.md).

### IP-, MAC- und E-Mail-Adressen ausblenden

Diese drei Schalter sind für Dokus gedacht, die du teilen willst, zum Beispiel in einem Forum. Ausgeblendete Stellen erscheinen als `•••`. Passwörter, Tokens und Schlüssel werden immer ausgeblendet, unabhängig von diesen Schaltern. Details stehen unter [Datenschutz und Sicherheit](privacy.md).

### Diagnose- und Einstellungs-Entitäten nicht mitzählen

Viele Geräte bringen Entitäten wie Signalstärke oder Firmware-Version mit. Würden sie mitgezählt, wären die Zahlen pro Raum und Gerät aufgebläht. Ist die Option an, bleiben sie außen vor.

### Dateien speichern

An: DocuHome schreibt Markdown, HTML und ein MkDocs-Projekt in den Ordner `docuhome` deiner Konfiguration. Aus: Die Doku wird nur in der Seitenleiste angezeigt. Siehe [Dateien](usage/files.md).
