from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "desktop" / "workbench_studio.py"


def test_native_workbench_uses_large_keyboard_accessible_controls() -> None:
    source = SOURCE.read_text(encoding="utf-8")
    assert "padding=(13, 13), focusthickness=2" in source
    assert "padding=(15, 14)" in source
    assert "padding=(12, 12)" in source
    assert "rowheight=40" in source
