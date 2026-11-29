# Contributing

Bug reports, ideas and pull requests are welcome in the [repository on GitHub](https://github.com/PXLJAKE/ha-docuhome).

## Report a problem

Open an [issue](https://github.com/PXLJAKE/ha-docuhome/issues) and include:

- your Home Assistant version and the DocuHome version
- what you expected and what happened
- the [diagnostics file](troubleshooting.md#download-diagnostics) and, if there is one, the log entry

## Development

You need Python 3.13.

```bash
pip install -r requirements_test.txt
ruff check . && ruff format --check . && pytest
```

The integration is in `custom_components/docuhome/`. The tests in `tests/` set up a small test home and build the document.

Please send changes as a pull request. Every pull request is checked automatically: the HACS validation, hassfest, ruff and the tests.

## Work on this website

The sources of this website are in the folder `website/` of the repository, with the pages in `website/docs/en/` and `website/docs/de/`. Please change both languages together.

```bash
cd website
pip install --require-hashes -r requirements.txt
mkdocs serve
```

`./build.sh` builds the site the way it is published.

## Licence

DocuHome is published under the [Apache-2.0 licence](https://github.com/PXLJAKE/ha-docuhome/blob/main/LICENSE).
