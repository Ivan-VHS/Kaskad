"""Canonical K3 representation and text-codec boundary."""

from .codec import (
    GROUP_MAX, GROUP_MIN, RADIX, K3SyntaxError,
    evaluate_coefficients, format_k3, parse_k3, to_groups,
)

__all__ = [
    "GROUP_MAX", "GROUP_MIN", "RADIX", "K3SyntaxError",
    "evaluate_coefficients", "format_k3", "parse_k3", "to_groups",
]
