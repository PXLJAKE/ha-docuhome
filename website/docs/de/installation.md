# Installation

## Voraussetzungen

- Home Assistant **2025.3** oder neuer.
- [HACS](https://hacs.xyz/) ist installiert.
- Du bist als Administrator angemeldet. Nur Administratoren sehen das DocuHome-Panel.

## Über HACS installieren

Am schnellsten geht es mit diesem Knopf. Er öffnet DocuHome direkt in deinem HACS:

[![In HACS öffnen](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=PXLJAKE&repository=ha-docuhome&category=integration)

Oder von Hand:

1. HACS öffnen, dann oben rechts **⋮ → Benutzerdefinierte Repositories**.
2. `https://github.com/PXLJAKE/ha-docuhome` mit dem Typ **Integration** hinzufügen.
3. **DocuHome** installieren und Home Assistant neu starten.

!!! note "Offen: HACS-Standardkatalog"
    DocuHome ist noch nicht im HACS-Standardkatalog. Bis dahin ist der Schritt über die benutzerdefinierten Repositories nötig.

## Einrichten

1. **Einstellungen → Geräte & Dienste → Integration hinzufügen** öffnen und **DocuHome** wählen.
2. Es öffnet sich ein Dialog mit allen Einstellungen. Die Standardwerte passen für die meisten Installationen, du kannst also einfach auf **Absenden** klicken. Jede Option ist unter [Konfiguration](configuration.md) beschrieben.

DocuHome lässt sich pro Home Assistant nur einmal einrichten.

## Der erste Lauf

Wenige Sekunden nach dem Einrichten erstellt DocuHome die Doku zum ersten Mal. Danach erscheint **DocuHome** in der Seitenleiste. Steht dort noch, dass die Doku gerade erstellt wird, warte einen Moment. Die Seite lädt von selbst neu.

Nach einem Neustart von Home Assistant wartet DocuHome zwei Minuten, bevor es die Doku erstellt. So haben deine Integrationen Zeit zu starten, und Geräte werden nicht nur deshalb als nicht verfügbar gemeldet, weil Home Assistant noch hochfährt. Öffnest du das Panel früher, wird die Doku sofort erstellt.

## Aktualisieren

HACS zeigt neue Versionen an. Starte Home Assistant nach einem Update neu.

## Entfernen

1. **Einstellungen → Geräte & Dienste → DocuHome → ⋮ → Löschen**.
2. DocuHome in HACS deinstallieren und Home Assistant neu starten.
3. Die erzeugten Dateien bleiben in `/config/docuhome/` liegen. Lösche den Ordner, wenn du sie nicht mehr brauchst.
