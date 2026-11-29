# Auffälligkeiten

Das Kapitel **Auffälligkeiten** listet auf, was nicht rund läuft. Jeder Eintrag beantwortet drei Fragen: **was** stimmt nicht, **warum**, und **was tun**.

![Auffälligkeiten mit Erklärung](../../assets/panel-auffaelligkeiten.png)

## Was DocuHome prüft

| Prüfung | Warum das wichtig ist | Was tun |
|---|---|---|
| Eine Integration läuft nicht (Start fehlgeschlagen, neuer Versuch, Update fehlgeschlagen, …) | Home Assistant konnte sie nicht richtig starten | Unter **Einstellungen → Geräte & Dienste** neu laden oder neu anmelden |
| Ein Gerät hat nicht verfügbare Entitäten | Home Assistant bekommt keine Werte. Meist ist das Gerät aus, außer Reichweite oder die Batterie ist leer | Gerät prüfen. Wird es nicht mehr genutzt, löschen oder deaktivieren |
| Eine Automation oder ein Skript ist fehlerhaft | Die Einstellungen sind ungültig, deshalb läuft sie nicht | Öffnen und speichern, Home Assistant zeigt dann den Fehler an |
| Eine Automation, ein Skript, eine Szene oder ein Dashboard nutzt eine Entität, die es nicht mehr gibt | Die Entität wurde gelöscht oder umbenannt, dieser Teil läuft ins Leere | Die neue Entität eintragen oder den Teil entfernen |

Dazu kommt ein **Hinweis**, der nicht als Auffälligkeit zählt:

- **Geräte ohne Bereich.** Ohne Bereich tauchen sie in Raum-Ansichten und Sprachbefehlen nicht auf.

## Was bewusst nicht gemeldet wird

- **Deaktivierte** Integrationen und Geräte werden nicht gemeldet. Du hast sie absichtlich abgeschaltet.
- **Diagnose- und Einstellungs-Entitäten** zählen nicht mit, wenn die passende [Option](../configuration.md#diagnose-und-einstellungs-entitaten-nicht-mitzahlen) an ist.
- **Aktionen auf Dashboard-Knöpfen** wie `light.toggle` sehen aus wie Entitäts-IDs, werden aber nicht als fehlende Entität gemeldet.
- **Dateinamen** wie `image.png` in einer Bild-Karte werden ebenfalls nicht mit Entitäten verwechselt.

## Benachrichtigt werden

Die Anzahl der Auffälligkeiten gibt es auch als Sensor. Eine Beispiel-Automation steht unter [Entitäten und Aktion](entities.md#beispiel-benachrichtigung-bei-neuen-auffalligkeiten).
