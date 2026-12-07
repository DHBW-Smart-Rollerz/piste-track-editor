"""PISTE – Prozeduraler & Interaktiver STrecken-Editor."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # Repo-Wurzel (src/piste/__init__.py → ../..)
TD = ROOT / "extern" / "track-description"  # Format, Regelwerk und Validatoren (Git-Submodul, nur lesen)
