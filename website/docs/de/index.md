# DocuHome

**Die Doku für dein Home Assistant, die sich selbst schreibt.**

DocuHome ist eine eigene Integration für Home Assistant. Sie erstellt eine verständliche Dokumentation deines Setups: Etagen und Bereiche, welche Geräte wo stehen, was jede Automation in Klartext macht, wo eine Entität benutzt wird und was gerade nicht stimmt. Du liest sie in der Seitenleiste und bekommst sie zusätzlich als Markdown, als einzelne HTML-Seite und als fertiges MkDocs-Projekt.

![DocuHome in der Seitenleiste](../assets/panel.png)

## Was du bekommst

- **Etagen und Bereiche** mit der Anzahl der Geräte und Entitäten pro Raum.
- **Geräte nach Raum** mit Hersteller, Modell, Integration und Firmware. Die Spalte **„Benutzt in“** zeigt, in welchen Automationen, Skripten, Szenen und Dashboards ein Gerät vorkommt.
- **Automationen und Skripte in Klartext**, zum Beispiel: *Wann: Flur Bewegung wechselt zu „on“ · Dann: Aktion „light.turn_on“ für Flurlicht.* Bausteine, die DocuHome nicht kennt, werden mit ihrem Typ benannt. Es wird nichts dazuerfunden.
- **Integrationen** mit ihrem Status, dazu Szenen, Helfer, Dashboards und Netzwerk-Adressen.
- **Auffälligkeiten mit Erklärung**: was nicht stimmt, warum, und was du tun kannst.
- **Änderungen seit dem letzten Lauf**: was neu ist, entfernt oder umbenannt wurde.
- **Schwärzen**: Passwörter, Tokens und Schlüssel werden immer ausgeblendet. IP-, MAC- und E-Mail-Adressen sind standardmäßig ausgeblendet.

![Automationen in Klartext](../assets/panel-automationen.png)

## Für wen es gedacht ist

DocuHome läuft auf jeder Installationsart von Home Assistant, weil es eine Integration ist und kein Add-on. Es braucht keine zusätzlichen Python-Pakete und baut keine Verbindungen nach außen auf. Damit passt es auch auf kleine Hardware wie einen Raspberry Pi. Die Gründe stehen unter [Wann DocuHome läuft](schedule.md).

## Abgrenzung zu ähnlichen Projekten

- [layvo Doku](https://github.com/markus321/ha-doc-addon) erstellt ein PDF. Es ist ein Add-on und läuft damit nur auf Home Assistant OS oder Supervised.
- [Device Inventory](https://github.com/AlphaLima/ha-device-inventory) und [Entity Inventory](https://github.com/AlphaLima/ha-entity-inventory) sind Inventarlisten.
- DocuHome ist eine HACS-Integration für jede Installationsart. Der Schwerpunkt liegt auf Klartext, „Benutzt in“, Schwärzen und Markdown.

## Nächste Schritte

1. [DocuHome installieren](installation.md)
2. [Die Einstellungen ansehen](configuration.md)
3. [Das Panel kennenlernen](usage/panel.md)
