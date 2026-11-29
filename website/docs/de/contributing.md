# Mitmachen

Fehlermeldungen, Ideen und Pull Requests sind im [Repository auf GitHub](https://github.com/PXLJAKE/ha-docuhome) willkommen.

## Ein Problem melden

Lege ein [Issue](https://github.com/PXLJAKE/ha-docuhome/issues) an und nenne:

- deine Version von Home Assistant und von DocuHome
- was du erwartet hast und was passiert ist
- die [Diagnose-Datei](troubleshooting.md#diagnose-herunterladen) und, falls vorhanden, den Eintrag im Protokoll

## Entwicklung

Du brauchst Python 3.13.

```bash
pip install -r requirements_test.txt
ruff check . && ruff format --check . && pytest
```

Die Integration liegt in `custom_components/docuhome/`. Die Tests in `tests/` richten ein kleines Test-Zuhause ein und erstellen das Dokument.

Schicke Änderungen bitte als Pull Request. Jeder Pull Request wird automatisch geprüft: HACS-Validierung, hassfest, ruff und die Tests.

## An dieser Website arbeiten

Die Quellen dieser Website liegen im Ordner `website/` des Repositorys, die Seiten in `website/docs/en/` und `website/docs/de/`. Ändere bitte immer beide Sprachen zusammen.

```bash
cd website
pip install --require-hashes -r requirements.txt
mkdocs serve
```

`./build.sh` baut die Seite so, wie sie veröffentlicht wird.

## Lizenz

DocuHome steht unter der [Apache-2.0-Lizenz](https://github.com/PXLJAKE/ha-docuhome/blob/main/LICENSE).
