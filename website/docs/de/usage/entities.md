# Entitäten und Aktion

DocuHome legt ein Dienst-Gerät namens **DocuHome** mit drei Sensoren und einem Knopf an, dazu eine Aktion.

## Entitäten

| Entität | Deutscher Name | Was sie zeigt |
|---|---|---|
| Sensor | **Auffälligkeiten** | Anzahl der Auffälligkeiten. Das Attribut `items` nennt bis zu 20 davon, jeweils mit `what`, `why` und `todo` |
| Sensor | **Änderungen** | Anzahl der Änderungen seit dem letzten Lauf. Das Attribut `items` nennt bis zu 20 davon |
| Sensor | **Zuletzt erstellt** | Zeitpunkt des letzten Laufs. Das Attribut `reason` sagt, *warum* er lief. Weitere Attribute: `duration_ms`, `files_written`, `output_dir` |
| Knopf | **Doku jetzt erstellen** | erstellt die Doku sofort |

!!! info "Die Entitäts-IDs hängen von deiner Sprache ab"
    Home Assistant leitet die Entitäts-IDs aus den Namen in deiner Sprache ab. Auf einem deutschen System heißt der Sensor für Auffälligkeiten `sensor.docuhome_auffalligkeiten`, auf einem englischen `sensor.docuhome_issues`. Die genauen IDs findest du auf der Geräteseite von DocuHome.

Die Sensoren sind nicht verfügbar, bis die erste Doku erstellt wurde.

Die langen Attribute (`items`, `output_dir`, `files_written`, `duration_ms`) werden nicht in der Recorder-Datenbank gespeichert und lassen sie deshalb nicht wachsen.

## Aktion `docuhome.generate`

Erstellt die Doku sofort. Fragst du eine Antwort ab, bekommst du:

| Feld | Bedeutung |
|---|---|
| `generated` | Zeitpunkt des Laufs |
| `problems` | Anzahl der Auffälligkeiten |
| `changes` | Anzahl der Änderungen seit dem letzten Lauf |
| `files_written` | Anzahl der Dateien, die wirklich geschrieben wurden |
| `output_dir` | Ordner der Dateien, leer, wenn das Speichern aus ist |

```yaml
action: docuhome.generate
response_variable: result
```

## Beispiel: Benachrichtigung bei neuen Auffälligkeiten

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

Die Bedingung sorgt dafür, dass du nur benachrichtigt wirst, wenn die Zahl steigt.
