# Datenschutz und Sicherheit

Die Doku eines Smart Home enthält Dinge, die nicht öffentlich werden sollen. DocuHome ist von Haus aus vorsichtig.

## Was immer ausgeblendet wird

Unabhängig von deinen Einstellungen werden diese Stellen durch `•••` ersetzt:

- Benutzername und Passwort in einer Adresse, zum Beispiel `http://benutzer:passwort@…`
- Geheimnisse im Abfrage-Teil einer Adresse, zum Beispiel `?token=…`, `?api_key=…` oder `?password=…`
- lange Tokens und Schlüssel, etwa Zugangs-Tokens

## Was standardmäßig ausgeblendet wird

Drei Optionen sind standardmäßig an und lassen sich in den [Einstellungen](configuration.md#ip-mac-und-e-mail-adressen-ausblenden) abschalten:

- IP-Adressen (IPv4 und IPv6)
- MAC-Adressen
- E-Mail-Adressen

Im Überblick der Doku steht immer, was ausgeblendet wurde. So weiß ein Leser, warum `•••` erscheint.

!!! warning "Vor dem Teilen prüfen"
    Das Schwärzen arbeitet mit Mustern. Es kann nicht wissen, dass der Name eines Geräts oder Bereichs privat ist. Lies das Dokument einmal durch, bevor du es veröffentlichst.

## Wer die Doku sehen kann

- Das **Panel** ist nur für Administratoren sichtbar. Die Daten werden über die angemeldete Verbindung zu Home Assistant geladen, und auch diese Abfragen sind auf Administratoren beschränkt.
- Die **Dateien** liegen in `/config/docuhome/` und nicht in `/config/www/`. Home Assistant liefert sie nicht über das Web aus.

## Keine Verbindungen nach außen

DocuHome stellt keine Netzwerk-Anfragen. Es braucht kein Cloud-Konto, lädt keine Schriften oder Skripte von anderen Servern und sendet keine Nutzungsdaten. Die heruntergeladene HTML-Seite ist in sich vollständig und funktioniert offline.

## Diagnose

Der Diagnose-Download der Integration enthält nur deine DocuHome-Einstellungen und Zahlen des letzten Laufs (Zeitpunkt, Grund, Dauer, Anzahlen, Kapitel, Fehler). Er enthält keine Gerätenamen und keine Adressen.
