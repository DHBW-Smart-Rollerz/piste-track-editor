"""Check a track file with the 3 validators from track-description."""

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
    """Run one validator as a separate process. Passed = exit code 0."""
    script = TD / "scripts" / f"validate_{name}.py"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")  # no __pycache__ inside the submodule
    proc = subprocess.run([sys.executable, str(script), str(path)], capture_output=True, text=True, env=env,
                          check=False)
    return Result(passed=proc.returncode == 0, output=(proc.stdout + proc.stderr).strip())


def validate(path: Path) -> dict[str, Result]:
    """Run all 3 validators in order: {"schema": Result, "geometry": Result, "regulations": Result}."""
    return {name: run(name, Path(path)) for name in VALIDATORS}
