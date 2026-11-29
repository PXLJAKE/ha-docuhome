# FAQ

## Warum ist „Benutzt in“ bei manchen Geräten leer?

DocuHome wertet Automationen, Skripte, Szenen und Dashboards aus. Vorlagen in Template-Sensoren werden nicht ausgewertet. Ein Gerät, das nur dort vorkommt, zeigt deshalb nichts unter „Benutzt in“.

## Ich habe die Doku mit Adressen erzeugt und will sie jetzt teilen

Schalte das Ausblenden der Adressen in den [Einstellungen](configuration.md#ip-mac-und-e-mail-adressen-ausblenden) wieder ein. DocuHome erstellt die Doku dann neu. Lade sie danach noch einmal herunter.

## Warum heißt die Entität anders als in den Beispielen?

Home Assistant leitet Entitäts-IDs aus den Namen in deiner Sprache ab. Siehe [Entitäten und Aktion](usage/entities.md).

## Bremst DocuHome meinen Raspberry Pi?

Es ist so gebaut, dass es das nicht tut. Es arbeitet nur, wenn etwas einen Lauf auslöst, und liest nur, was schon im Speicher liegt. Siehe [Wann DocuHome läuft](schedule.md).

## Können Nutzer ohne Admin-Rechte die Doku lesen?

Im Panel nicht. Du kannst die heruntergeladene HTML-Seite oder die Dateien aus `/config/docuhome/` weitergeben.

## Gibt es die Doku in einer weiteren Sprache?

Die erzeugte Doku gibt es auf Deutsch und Englisch. Weitere Sprachen gibt es derzeit nicht.

## Gibt es so etwas nicht schon?

Es gibt verwandte Projekte mit anderem Schwerpunkt. Siehe [Abgrenzung zu ähnlichen Projekten](index.md#abgrenzung-zu-ahnlichen-projekten).
