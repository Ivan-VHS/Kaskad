"""Reference implementation of the Vyunenko K3 cascade system."""

from .core import (
    GROUP_MAX,
    GROUP_MIN,
    K3SyntaxError,
    RADIX,
    add,
    compare,
    deserialize_k3,
    divmod_radix,
    equal,
    low_groups,
    is_unit_mod_radix,
    congruent_mod_radix_power,
    distance_1000,
    evaluate_coefficients,
    format_k3,
    multiply,
    normalize,
    parse_k3,
    parse_k3_pad,
    parse_k3_raw,
    residue,
    serialize_k3,
    shift_coefficients,
    subtract,
    to_groups,
    valuation_1000,
)

from .terminal import (
    TerminalIntegralError,
    render_terminal_integral,
    terminal_integral,
    terminal_integral_k3,
)

from .right_zero_words import Word, right_zero_word
from .proof_frontier import build_proof_frontier

__version__ = "0.2.0"

__all__ = [
    "GROUP_MAX",
    "GROUP_MIN",
    "K3SyntaxError",
    "RADIX",
    "__version__",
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
    "TerminalIntegralError",
    "render_terminal_integral",
    "terminal_integral",
    "terminal_integral_k3",
    "Word",
    "right_zero_word",
    "build_proof_frontier",
]
