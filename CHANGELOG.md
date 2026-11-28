# Changelog

## 0.1.0 – 2026-11-28

Erste Version.

- Automatische Doku deines Home Assistant: Etagen und Bereiche, Geräte nach Raum mit „Benutzt in“, Integrationen mit Status, Automationen und Skripte in Klartext, Szenen, Helfer, Dashboards, Netzwerk-Adressen.
- Auffälligkeiten mit Erklärung (was, warum, was tun) und Änderungen seit dem letzten Lauf.
- Schwärzen: Passwörter und Schlüssel immer, IP-, MAC- und E-Mail-Adressen standardmäßig.
- Übersichtliche Darstellung: Kennzahlen als anklickbare Kacheln, Automationen und Auffälligkeiten als Karten, farbige Status-Marken, auf dem Handy werden breite Tabellen zu Karten.
- Seitenleisten-Panel (nur Admins) mit Suche und Download als HTML oder Markdown.
- Dateien in `/config/docuhome/`: eine HTML-Seite, Markdown und ein fertiges MkDocs-Projekt. Unveränderte Dateien werden nicht neu geschrieben.
- Ereignisgesteuert (15 Minuten nach einer Änderung) plus Zeitplan, Button, Sensoren, Aktion `docuhome.generate`, Diagnose.
- Einrichtung im UI, Deutsch und Englisch.
