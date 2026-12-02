"""Compatibility facade for the historic Kaskad K3 reference-core API.

The canonical implementations live in syntax, arithmetic and serialization.
This module only preserves the former import path; it does not own math.
"""

from .syntax import (
    GROUP_MAX,
    GROUP_MIN,
    K3SyntaxError,
    RADIX,
    _GROUP_PATTERN,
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
from .arithmetic import (
    add,
    compare,
    divmod_radix,
    equal,
    is_unit_mod_radix,
    low_groups,
    congruent_mod_radix_power,
    distance_1000,
    multiply,
    residue,
    shift_coefficients,
    subtract,
    valuation_1000,
)
from .serialization import deserialize_k3, serialize_k3

__all__ = [
    "GROUP_MAX",
    "GROUP_MIN",
    "K3SyntaxError",
    "RADIX",
    "add",
    "compare",
    "deserialize_k3",
    "divmod_radix",
    "equal",
    "low_groups",
    "is_unit_mod_radix",
    "congruent_mod_radix_power",
    "distance_1000",
    "evaluate_coefficients",
    "format_k3",
    "multiply",
    "normalize",
    "parse_k3",
    "parse_k3_pad",
    "parse_k3_raw",
    "residue",
    "serialize_k3",
    "shift_coefficients",
    "subtract",
    "to_groups",
    "valuation_1000",
]
