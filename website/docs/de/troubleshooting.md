# Fehlersuche

!!! note "Offen: Erfahrung aus echten Installationen"
    DocuHome ist neu. Die Ursachen unten sind aus der Funktionsweise der Integration abgeleitet und noch nicht aus vielen echten Meldungen. Stößt du auf etwas, das hier fehlt, [melde es bitte](https://github.com/PXLJAKE/ha-docuhome/issues).

## DocuHome fehlt in der Seitenleiste

- Das Panel wird nur **Administratoren** angezeigt.
- Die Integration muss unter **Einstellungen → Geräte & Dienste** eingerichtet sein. Die Installation in HACS allein reicht nicht. Siehe [Installation](installation.md#einrichten).
- Nach dem Installieren oder Aktualisieren in HACS muss Home Assistant neu gestartet werden.
- Lade die Seite im Browser neu oder starte die App neu, damit die Seitenleiste neu geladen wird.

## Das Panel meldet dauerhaft, dass die Doku erstellt wird

Die Seite fragt alle paar Sekunden erneut nach. Bleibt die Meldung stehen, drücke **Jetzt neu erstellen**. Erscheint ein Fehler oder passiert nichts, sieh unter **Einstellungen → System → Protokolle** nach und suche nach `docuhome`.

## Keine Dateien in `/config/docuhome/`

- Prüfe, ob **Dateien speichern** in den [Einstellungen](configuration.md#dateien-speichern) an ist.
- Lässt sich der Ordner nicht beschreiben, zeigt das Panel die Fehlermeldung unter der Statuszeile, und im Protokoll steht eine Warnung, die mit `DocuHome could not write to` beginnt.
- In der Statuszeile steht *unverändert, nichts neu geschrieben*, wenn sich der Inhalt nicht geändert hat. Das ist Absicht, siehe [Dateien](usage/files.md#nur-geanderte-dateien-werden-geschrieben).

## Es wird eine Auffälligkeit gemeldet, die keine ist

- **Nicht verfügbar direkt nach einem Neustart:** Erstelle die Doku ein paar Minuten später noch einmal.
- **Ein Gerät, das absichtlich aus ist:** Deaktiviere das Gerät oder die Entität in Home Assistant. Deaktivierte Geräte werden nicht gemeldet.
- **Eine fehlende Entität, die es doch gibt:** [Melde das bitte](https://github.com/PXLJAKE/ha-docuhome/issues) und füge den betroffenen Teil der Automation oder des Dashboards bei.

## Die Sensoren sind nicht verfügbar

Sie werden verfügbar, sobald die erste Doku erstellt wurde, spätestens etwa zwei Minuten nach einem Start von Home Assistant.

## Debug-Protokoll einschalten

Trage das in die `configuration.yaml` ein und starte Home Assistant neu:

```yaml
logger:
  logs:
    custom_components.docuhome: debug
```

Jeder Lauf schreibt dann eine Zeile mit dem Grund, der Dauer und der Anzahl der geschriebenen Dateien.

## Diagnose herunterladen

**Einstellungen → Geräte & Dienste → DocuHome → ⋮ → Diagnose herunterladen**. Die Datei enthält deine DocuHome-Einstellungen und die Zahlen des letzten Laufs, aber keine Namen und keine Adressen. Hänge sie an, wenn du ein Problem meldest.
