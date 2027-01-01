#!/usr/bin/env python3
"""Check DAKEXE v1 layout arithmetic with exact uint64 bounds."""
from __future__ import annotations
import json
from pathlib import Path

MAX_U64 = (1 << 64) - 1
HEADER = 96
ALIGNMENT = 8
MAX_MANIFEST = 1_048_576
MAX_PAYLOAD = 536_870_912

def add_u64(left: int, right: int) -> int:
    if left < 0 or right < 0 or left > MAX_U64 - right:
        raise OverflowError("uint64 addition overflow")
    return left + right

def align8(value: int) -> int:
    if value < 0 or value > MAX_U64 - 7:
        raise OverflowError("uint64 alignment overflow")
    return (value + 7) & ~7

def main() -> int:
    vectors = json.loads(Path(__file__).with_name("overflow-vectors.v1.json").read_text(encoding="utf-8"))
    if vectors["header_size"] != HEADER or vectors["alignment"] != ALIGNMENT:
        raise AssertionError("format constants drifted")
    for manifest_size in vectors["valid_manifest_sizes"]:
        result = align8(add_u64(HEADER, manifest_size))
        assert result % ALIGNMENT == 0 and result >= HEADER + manifest_size
    assert [align8(HEADER + n) for n in (1, 8, 9)] == [104, 104, 112]
    assert align8(HEADER + MAX_MANIFEST) == 1_048_672
    for invalid in (lambda: add_u64(MAX_U64, 1), lambda: align8(MAX_U64)):
        try:
            invalid()
        except OverflowError:
            continue
        raise AssertionError("overflow vector was not rejected")
    assert MAX_PAYLOAD == 512 * 1024 * 1024
    print("Kaskad DAK layout vectors passed")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
