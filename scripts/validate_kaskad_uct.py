#!/usr/bin/env python3
"""Validate the KASKAD-UCT registry, Library import manifest and Volume 2 passport."""
from __future__ import annotations

import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "docs" / "KASKAD_UNIFIED_THEORY_REGISTRY.v1.json"
MANIFEST = ROOT / "docs" / "library-import" / "2026-12-31" / "manifest.json"
EDITION = ROOT / "book" / "edition.v2.json"
DIAGRAM = ROOT / "assets" / "kaskad-uct-architecture.svg"


def load(path: Path):
    if not path.is_file():
        raise ValueError(f"required file is missing: {path.relative_to(ROOT)}")
    return json.loads(path.read_text(encoding="utf-8"))


def require_path(value: str, label: str) -> None:
    target = ROOT / value
    if not target.exists():
        raise ValueError(f"{label} points to missing path: {value}")


def main() -> int:
    registry = load(REGISTRY)
    manifest = load(MANIFEST)
    edition = load(EDITION)

    if registry.get("theory_id") != "KASKAD-UCT-1.0":
        raise ValueError("unexpected theory_id in registry")

    theories = registry.get("theories")
    if not isinstance(theories, list) or not theories:
        raise ValueError("theory registry must be a non-empty array")

    ids = [item.get("id") for item in theories]
    if any(not item for item in ids) or len(ids) != len(set(ids)):
        raise ValueError("theory IDs must be present and unique")

    for theory in theories:
        for key in ("name", "role", "scope", "canonical_source", "maturity"):
            if key not in theory:
                raise ValueError(f"{theory.get('id')}: missing {key}")
        require_path(theory["canonical_source"], f"{theory['id']}.canonical_source")

    sources = manifest.get("sources")
    if not isinstance(sources, list) or not sources:
        raise ValueError("Library import manifest must list source snapshots")
    import_paths = [item.get("repository_path") for item in sources]
    if len(import_paths) != len(set(import_paths)):
        raise ValueError("Library import manifest contains duplicate repository paths")
    for item in sources:
        if not item.get("role") or not item.get("source"):
            raise ValueError("each Library snapshot needs a role and source")
        require_path(item["repository_path"], "Library snapshot")

    volume = edition.get("volume", {})
    if volume.get("theory_id") != registry["theory_id"]:
        raise ValueError("book passport and theory registry identifiers differ")
    require_path(volume.get("canonical_source", ""), "book canonical source")
    for source in edition.get("sources", []):
        require_path(source["path"], "book source")
    for key in ("script", "diagram"):
        require_path(edition["build"][key], f"book build.{key}")

    ET.parse(DIAGRAM)
    print(
        "KASKAD-UCT validation passed: "
        f"{len(theories)} theory entries, {len(sources)} Library snapshots, "
        f"{len(edition.get('sources', []))} book sources."
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(f"KASKAD-UCT validation failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
