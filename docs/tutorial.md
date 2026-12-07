# Tutorial

Wächst mit dem Projekt. Aktuell nur der Einstieg.

## Quick Start

```bash
git submodule update --init        # track-description holen
uv sync --python 3.11
uv run pytest                      # prüft u. a. eine Strecke mit den 3 Validatoren
```

Eine eigene Datei prüfen:

```python
from piste.validate import validate
result = validate("pfad/zur/strecke.yaml")   # {"schema": Result, "geometry": Result, "regulations": Result}
```

Achtung: Die Datei braucht oben `$schema:` mit dem **relativen** Pfad zu
`extern/track-description/caudri-track.schema.yaml`, sonst meldet schon der Schema-Validator einen Fehler.

## Wie erweitert man das?

Folgt, sobald es erste Bausteine gibt (neues Verfahren, neuer Baustein, neues Fitness-Teilziel).
