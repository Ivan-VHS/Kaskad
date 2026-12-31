#!/usr/bin/env python3
"""Build the KASKAD-UCT second volume from the repository's canonical Markdown source."""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "KASKAD_UNIFIED_THEORY.md"
REGISTRY = ROOT / "docs" / "KASKAD_UNIFIED_THEORY_REGISTRY.v1.json"
DIAGRAM = ROOT / "assets" / "kaskad-uct-architecture.svg"
OUTPUT = ROOT / "book" / "build"
STEM = "KASKAD-UCT-Volume-02"

def require(command: str) -> str:
    found = shutil.which(command)
    if not found:
        raise SystemExit(f"Required command not found: {command}")
    return found

def check() -> None:
    missing = [p for p in (SOURCE, REGISTRY, DIAGRAM) if not p.is_file()]
    if missing:
        raise SystemExit("Missing build inputs: " + ", ".join(str(p.relative_to(ROOT)) for p in missing))
    if SOURCE.stat().st_size < 20_000:
        raise SystemExit("Canonical theory source is unexpectedly small.")
    print("KASKAD-UCT source, registry and diagram are present.")

def build() -> None:
    pandoc = require("pandoc")
    libreoffice = require("libreoffice")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    docx = OUTPUT / f"{STEM}.docx"
    cmd = [
        pandoc, str(SOURCE), "--from=markdown+yaml_metadata_block",
        "--to=docx", "--standalone", "--toc", "--number-sections",
        "--toc-depth=2", "--resource-path", f"{ROOT / 'docs'}:{ROOT / 'assets'}",
        "--output", str(docx)
    ]
    subprocess.run(cmd, cwd=ROOT, check=True)
    subprocess.run([
        libreoffice, "--headless", "--convert-to", "pdf",
        "--outdir", str(OUTPUT), str(docx)
    ], cwd=ROOT, check=True)
    pdf = OUTPUT / f"{STEM}.pdf"
    if not pdf.is_file() or pdf.stat().st_size < 10_000:
        raise SystemExit("PDF export did not produce a valid output.")
    print(f"Built: {docx.relative_to(ROOT)}")
    print(f"Built: {pdf.relative_to(ROOT)}")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("check", "build"))
    args = parser.parse_args()
    check()
    if args.mode == "build":
        build()
    return 0

if __name__ == "__main__":
    sys.exit(main())
