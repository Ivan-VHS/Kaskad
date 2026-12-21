"""Compatibility facade for canonical K3 representation operations.

The implementation lives in :mod:`kaskad_k3.syntax`. This module keeps the
historic subpackage import path without introducing a second implementation.
"""

from ..syntax import (
    GROUP_MAX,
    GROUP_MIN,
    RADIX,
    K3SyntaxError,
    _coerce_coefficients,
    _format_magnitude_groups,
    _normalize_nonnegative,
    _require_int,
    evaluate_coefficients,
    format_k3,
    normalize,
    parse_k3,
    parse_k3_pad,
    parse_k3_raw,
    to_groups,
)

__all__ = [
    "GROUP_MAX",
    "GROUP_MIN",
    "RADIX",
    "K3SyntaxError",
    "evaluate_coefficients",
    "format_k3",
    "normalize",
    "parse_k3",
    "parse_k3_pad",
    "parse_k3_raw",
    "to_groups",
]
