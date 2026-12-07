"""Eine Streckendatei mit den 3 Validatoren aus track-description prüfen."""

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

from piste import TD

VALIDATORS = ("schema", "geometry", "regulations")


@dataclass
class Result:
    passed: bool
    output: str


def run(name: str, path: Path) -> Result:
    """Einen Validator als eigenen Prozess starten. Bestanden = Exit-Code 0."""
    script = TD / "scripts" / f"validate_{name}.py"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")  # keine __pycache__ im Submodul
    proc = subprocess.run([sys.executable, str(script), str(path)], capture_output=True, text=True, env=env,
                          check=False)
    return Result(passed=proc.returncode == 0, output=(proc.stdout + proc.stderr).strip())


def validate(path: Path) -> dict[str, Result]:
    """Alle 3 Validatoren nacheinander: {"schema": Result, "geometry": Result, "regulations": Result}."""
    return {name: run(name, Path(path)) for name in VALIDATORS}
