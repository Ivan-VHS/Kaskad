#!/usr/bin/env python3
"""Build a review manuscript from the KASKAD-UCT canonical Markdown source.

The generated DOCX/PDF are derived artifacts. Edit docs/KASKAD_UNIFIED_THEORY.md,
never the output files, then rebuild. The public book release remains a separate,
review-gated action.
"""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs" / "KASKAD_UNIFIED_THEORY.md"
OUTPUT = ROOT / "book" / "build"
STEM = "KASKAD-UCT-Volume-02"

def require(command: str) -> str:
    found = shutil.which(command)
    if not found:
        raise SystemExit(f"Required command not found: {command}")
    return found

def validate() -> None:
    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "validate_kaskad_uct.py")],
        cwd=ROOT, check=True
    )

def build() -> None:
    pandoc = require("pandoc")
    libreoffice = require("libreoffice")
    OUTPUT.mkdir(parents=True, exist_ok=True)
    docx = OUTPUT / f"{STEM}.docx"
    subprocess.run([
        pandoc, str(SOURCE), "--from=markdown+raw_html+yaml_metadata_block",
        "--to=docx", "--standalone",
        "--resource-path", f"{ROOT / 'docs'}:{ROOT / 'assets'}",
        "--output", str(docx)
    ], cwd=ROOT, check=True)
    subprocess.run([
        libreoffice, "--headless", "--convert-to", "pdf",
        "--outdir", str(OUTPUT), str(docx)
    ], cwd=ROOT, check=True)
    pdf = OUTPUT / f"{STEM}.pdf"
    if not docx.is_file() or docx.stat().st_size < 20_000:
        raise SystemExit("DOCX export did not produce a valid output.")
    if not pdf.is_file() or pdf.stat().st_size < 10_000:
        raise SystemExit("PDF export did not produce a valid output.")
    print(f"Built: {docx.relative_to(ROOT)}")
    print(f"Built: {pdf.relative_to(ROOT)}")

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("check", "build"))
    args = parser.parse_args()
    validate()
    if args.mode == "build":
        build()
    return 0

if __name__ == "__main__":
    sys.exit(main())
