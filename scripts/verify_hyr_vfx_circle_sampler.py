#!/usr/bin/env python3
"""Integer conformance check for the HYR circle-spawn direction table.

This verifies the finite direction-vector norm and representative radii using
the same truncation-toward-zero rule as C17 signed integer division. It does
not replace the native engine regression tests.
"""

from __future__ import annotations

DIRECTION_DENOMINATOR = 32767
DIRECTIONS: tuple[tuple[int, int], ...] = (
    (32767, 0), (30272, 12539), (23169, 23169), (12539, 30272),
    (0, 32767), (-12539, 30272), (-23169, 23169), (-30272, 12539),
    (-32767, 0), (-30272, -12539), (-23169, -23169), (-12539, -30272),
    (0, -32767), (12539, -30272), (23169, -23169), (30272, -12539),
)


def trunc_div(numerator: int, denominator: int) -> int:
    """Match C integer division for a positive denominator."""
    if denominator <= 0:
        raise ValueError("denominator must be positive")
    magnitude = abs(numerator) // denominator
    return -magnitude if numerator < 0 else magnitude


def verify_circle_sampler() -> dict[str, int | bool]:
    for index, (dx, dy) in enumerate(DIRECTIONS):
        if dx * dx + dy * dy > DIRECTION_DENOMINATOR * DIRECTION_DENOMINATOR:
            raise AssertionError(f"direction {index} lies outside the unit circle")

    radii = (1, 2, 3, 7, 16, 31, 127, 255, 1024, 4096, 65535, 2**20, 2**31 - 1)
    samples = 0
    for radius in radii:
        for dx, dy in DIRECTIONS:
            offset_x = trunc_div(radius * dx, DIRECTION_DENOMINATOR)
            offset_y = trunc_div(radius * dy, DIRECTION_DENOMINATOR)
            if offset_x * offset_x + offset_y * offset_y > radius * radius:
                raise AssertionError("fixed-point offset escaped the authored radius")
            samples += 1

    return {
        "passed": True,
        "directions": len(DIRECTIONS),
        "radii": len(radii),
        "samples": samples,
        "max_radius": max(radii),
    }


if __name__ == "__main__":
    print(verify_circle_sampler())
