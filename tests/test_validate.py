from piste import TD
from piste.validate import validate

MINIMAL = TD / "examples" / "minimal_example.yaml"


def test_yanniks_minimalbeispiel_schema_und_geometrie_gruen():
    # Stand 308dba9 (03.11.2026): schema und geometry bestehen, regulations nicht (fehlende Leitschilder).
    # Ändert Yannik das Beispiel, fällt dieser Test auf und wir schauen nach.
    result = validate(MINIMAL)
    assert set(result) == {"schema", "geometry", "regulations"}
    assert result["schema"].passed
    assert result["geometry"].passed
    assert not result["regulations"].passed


def test_kaputte_datei_faellt_durch(tmp_path):
    path = tmp_path / "kaputt.yaml"
    path.write_text("nur: text\n")
    result = validate(path)
    assert not result["schema"].passed
    assert "$schema" in result["schema"].output
