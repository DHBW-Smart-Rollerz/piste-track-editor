# PISTE

**P**rozeduraler & **I**nteraktiver **ST**recken-**E**ditor (procedural & interactive track editor) for the CAuDri
Challenge: creates tracks in the official [track-description](https://github.com/CAuDri/track-description) format and
checks them with its 3 validators. Documentation (German) is in [`docs/`](docs/).

## Structure

```
piste/
├── README.md
├── LICENSE                     MIT
├── NOTICE                      third-party code and its origin
├── pyproject.toml
├── extern/track-description/   format, rules, validators (git submodule, do not modify)
├── src/piste/
│   ├── __init__.py             paths (repo, track-description)
│   ├── track.py                track pieces (straight, arc) → track-description format
│   └── validate.py             check a track file with the 3 validators
├── tests/
│   ├── test_track.py
│   └── test_validate.py
└── docs/
```

| File | What it does |
| --- | --- |
| `src/piste/track.py` | builds `sections`, `connections` and `root` from a list of pieces (closed loop) |
| `src/piste/validate.py` | runs schema, geometry and regulations as separate processes, one result per validator |

## Docs (German)

- [tutorial.md](docs/tutorial.md): getting started, how to extend
- [entscheidungen.md](docs/entscheidungen.md): design decisions (problem → solution → limitation)
- [tests_und_evaluation.md](docs/tests_und_evaluation.md): test stages with command and expected output
- [ki_und_quellen.md](docs/ki_und_quellen.md): AI usage log and sources

## Quick Start

```bash
git clone --recurse-submodules <repo>   # or afterwards: git submodule update --init
uv sync --python 3.11
uv run pytest
```
