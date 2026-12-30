from __future__ import annotations

import tomllib
from pathlib import Path


def test_project_metadata_is_valid_toml_with_one_test_extra() -> None:
    project_file = Path(__file__).resolve().parents[1] / "pyproject.toml"
    payload = tomllib.loads(project_file.read_text(encoding="utf-8"))

    project = payload["project"]
    assert project["name"] == "kaskad-k3"
    assert project["authors"] == [{"name": "Ivan-VHS"}]
    assert project["keywords"] == [
        "K3",
        "positional-system",
        "radix-1000",
        "number-theory",
    ]
    assert project["optional-dependencies"]["test"] == ["pytest>=8.0"]
