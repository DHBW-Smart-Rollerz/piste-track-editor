# PISTE

**P**rozeduraler & **I**nteraktiver **ST**recken-**E**ditor für die CAuDri-Challenge: erzeugt Strecken im offiziellen
Format von [track-description](https://github.com/CAuDri/track-description) und prüft sie mit dessen 3 Validatoren.
Details stehen in [`docs/`](docs/).

## Aufbau

```
piste/
├── README.md
├── LICENSE                     MIT
├── NOTICE                      Herkunft von Fremdcode
├── pyproject.toml
├── extern/track-description/   Format, Regelwerk, Validatoren (Git-Submodul, nicht ändern)
├── src/piste/
│   ├── __init__.py             Pfade (Repo, track-description)
│   └── validate.py             Streckendatei mit den 3 Validatoren prüfen
├── tests/
│   └── test_validate.py
└── docs/
```

| Datei | was sie macht |
| --- | --- |
| `src/piste/validate.py` | startet schema, geometry und regulations als eigene Prozesse, Ergebnis je Validator |

## Doku

- [tutorial.md](docs/tutorial.md): Einstieg und „Wie erweitert man das?“
- [entscheidungen.md](docs/entscheidungen.md): Problem → Lösung → Grenze, laufend geführt
- [tests_und_evaluation.md](docs/tests_und_evaluation.md): Teststufen mit Befehl und erwarteter Ausgabe
- [ki_und_quellen.md](docs/ki_und_quellen.md): KI-Verzeichnis und Quellen

## Quick Start

```bash
git clone --recurse-submodules <repo>   # oder nachträglich: git submodule update --init
uv sync --python 3.11
uv run pytest
```
