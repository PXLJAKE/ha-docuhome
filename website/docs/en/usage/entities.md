# Entities and action

DocuHome adds a service device named **DocuHome** with three sensors and a button, plus one action.

## Entities

| Entity | English name | What it shows |
|---|---|---|
| Sensor | **Issues** | number of issues. The attribute `items` lists up to 20 of them, each with `what`, `why` and `todo` |
| Sensor | **Changes** | number of changes since the last run. The attribute `items` lists up to 20 of them |
| Sensor | **Last built** | time of the last run. The attribute `reason` says *why* it ran. Further attributes: `duration_ms`, `files_written`, `output_dir` |
| Button | **Build documentation now** | builds the documentation immediately |

!!! info "Entity IDs depend on your language"
    Home Assistant derives the entity IDs from the names in your language. On an English system the issue sensor is `sensor.docuhome_issues`, on a German system `sensor.docuhome_auffalligkeiten`. Look up the exact IDs on the DocuHome device page.

The sensors are unavailable until the first documentation has been built.

The long attributes (`items`, `output_dir`, `files_written`, `duration_ms`) are not stored in the recorder database, so they do not make it grow.

## Action `docuhome.generate`

Builds the documentation right now. If you ask for a response, you get:

| Field | Meaning |
|---|---|
| `generated` | time of the run |
| `problems` | number of issues |
| `changes` | number of changes since the last run |
| `files_written` | number of files that were actually written |
| `output_dir` | folder of the files, empty when saving files is off |

```yaml
action: docuhome.generate
response_variable: result
```

## Example: notification on new issues

```yaml
triggers:
  - trigger: state
    entity_id: sensor.docuhome_issues
conditions:
  - condition: template
    value_template: >
      {{ trigger.from_state is not none and
         trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}
actions:
  - action: notify.notify
    data:
      message: "DocuHome found {{ states('sensor.docuhome_issues') }} issues."
```

The condition makes sure you are only notified when the number goes up.
