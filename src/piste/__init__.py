"""PISTE – procedural & interactive track editor (Prozeduraler & Interaktiver STrecken-Editor)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]  # repo root (src/piste/__init__.py → ../..)
TD = ROOT / "extern" / "track-description"  # format, rules and validators (git submodule, read only)
