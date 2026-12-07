from piste import TD
from piste.validate import validate

MINIMAL = TD / "examples" / "minimal_example.yaml"


def test_minimal_example_passes_schema_and_geometry():
    # As of 308dba9 (2026-11-03): schema and geometry pass, regulations fails (missing guide signs).
    # If the example changes upstream, this test will notice.
    result = validate(MINIMAL)
    assert set(result) == {"schema", "geometry", "regulations"}
    assert result["schema"].passed
    assert result["geometry"].passed
    assert not result["regulations"].passed


def test_broken_file_fails(tmp_path):
    path = tmp_path / "broken.yaml"
    path.write_text("just: text\n")
    result = validate(path)
    assert not result["schema"].passed
    assert "$schema" in result["schema"].output
