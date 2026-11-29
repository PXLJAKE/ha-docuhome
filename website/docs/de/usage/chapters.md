# Kapitel der Doku

Die Doku besteht aus diesen Kapiteln, in dieser Reihenfolge. Bis auf den Überblick lässt sich jedes in den [Einstellungen](../configuration.md#kapitel) abschalten.

## Überblick

Eine kurze Einleitung, die Kennzahlen als Kacheln (Etagen, Bereiche, Geräte, Entitäten, Integrationen, Automationen, Skripte, Szenen, Helfer, Dashboards, Auffälligkeiten) und ein Hinweis, was ausgeblendet wurde.

## Etagen und Bereiche

Deine Bereiche, nach Etage gruppiert, jeweils mit der Anzahl der Geräte und Entitäten. Bereiche ohne Etage stehen getrennt.

## Geräte

Alle Geräte nach Bereich, mit Hersteller und Modell, Integration und Firmware. Die Spalte **„Benutzt in“** nennt die Automationen, Skripte, Szenen und Dashboards, in denen das Gerät oder eine seiner Entitäten vorkommt. Geräte ohne Bereich und Dienste (Einträge ohne festen Ort) bekommen eigene Gruppen.

## Integrationen

Jede eingerichtete Integration mit dem Titel ihres Eintrags, der Anzahl der Geräte und Entitäten und ihrem Status, zum Beispiel *läuft*, *Start fehlgeschlagen* oder *deaktiviert*.

## Automationen

Jede Automation als Karte mit einer Status-Marke (aktiv, ausgeschaltet, fehlerhaft) und drei Zeilen in Klartext:

- **Wann**: die Auslöser
- **Nur wenn**: die Bedingungen
- **Dann**: die Aktionen

![Automationen in Klartext](../../assets/panel-automationen.png)

Für die gängigen Bausteine schreibt DocuHome ganze Sätze. Alles andere wird ehrlich mit seinem Typ benannt, zum Beispiel als Auslöser „vom Typ …“. Es wird nichts versteckt und nichts erfunden.

Die Karte zeigt außerdem deine Beschreibung, den Modus, wann die Automation zuletzt ausgelöst wurde und welche Geräte und Entitäten sie betrifft. Beruht eine Automation auf einer Vorlage (Blueprint), steht das ebenfalls auf der Karte.

## Skripte

Wie bei den Automationen, mit dem Ablauf des Skripts.

## Szenen

Jede Szene mit den Entitäten, die sie setzt.

## Helfer

Deine Helfer nach Typ (Schalter, Zahl, Auswahl, Text, Datum/Zeit, Taste, Zähler, Timer, Zeitplan) mit ihrem aktuellen Wert und wo sie benutzt werden.

## Dashboards

Jedes Dashboard mit seinem Pfad, der Anzahl der Entitäten auf seinen Karten und der Anzahl der Entitäten, die es nicht mehr gibt.

## Netzwerk

Alle Geräte, von denen Home Assistant eine Netzwerk-Adresse kennt. Mit den Standardeinstellungen sind die Adressen selbst ausgeblendet.

## Auffälligkeiten

Was nicht rund läuft, jeweils mit Grund und Vorschlag. Siehe [Auffälligkeiten](issues.md).

## Änderungen seit dem letzten Lauf

Was seit dem vorigen Lauf neu ist, entfernt oder umbenannt wurde: Bereiche, Geräte, Integrationen, Automationen, Skripte, Helfer und Dashboards. Nach dem allerersten Lauf steht hier nur, dass der Vergleich mit dem nächsten Lauf beginnt.
