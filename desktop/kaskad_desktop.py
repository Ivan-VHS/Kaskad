"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

from pathlib import Path
import sys

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_SOURCE_ROOT / "src"))
sys.path.insert(0, str(_SOURCE_ROOT / "design-system"))

from workbench_studio import KaskadWorkbench  # noqa: E402


from kaskad_k3 import (  # noqa: E402
    add, compare, format_k3, k3_depth, multiply, parse_k3, subtract, to_groups, valuation_1000,
)


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, object]:
    """Evaluate one bounded operation and return deterministic display metadata."""
    if not isinstance(left, str) or not isinstance(right, str) or not left.strip() or not right.strip():
        raise ValueError("both K3 operands are required")
    if len(left) > 120 or len(right) > 120:
        raise ValueError("K3 operands are limited to 120 characters")
    left_value = parse_k3(left)
    right_value = parse_k3(right)
    if operation == "add":
        result_word = add(left, right)
    elif operation == "subtract":
        result_word = subtract(left, right)
    elif operation == "multiply":
        result_word = multiply(left, right)
    elif operation == "compare":
        comparison = compare(left, right)
        result_word = "<" if comparison < 0 else ">" if comparison > 0 else "="
    else:
        raise ValueError(f"Unsupported operation: {operation}")
    left_groups = tuple(to_groups(left_value))
    right_groups = tuple(to_groups(right_value))
    result_value = parse_k3(result_word) if operation != "compare" else None
    result_groups = tuple(to_groups(result_value)) if result_value is not None else ()
    trailing_zero_groups = valuation_1000(result_value) if result_value is not None else 0
    summary = (
        f"compare: {left} {result_word} {right}"
        if operation == "compare"
        else f"{operation}: {result_word}"
    )
    round_trip = (
        format_k3(parse_k3(result_word)) == result_word
        if result_value is not None
        else None
    )
    details = "\n".join((
        f"Operation:       {operation}",
        f"Left groups:     {list(left_groups)}",
        f"Right groups:    {list(right_groups)}",
        f"Result groups:   {list(result_groups) if result_groups else 'comparison only'}",
        f"Result depth:    {k3_depth(result_value) if result_value is not None else 'not applicable'}",
        f"Trailing groups: {trailing_zero_groups}",
        f"Round-trip:     {'PASS' if round_trip else 'not applicable'}",
    ))
    return {
        "result_word": result_word,
        "summary": summary,
        "details": details,
        "groups": result_groups,
        "trailing_zero_groups": trailing_zero_groups,
    }




if __name__ == "__main__":
    KaskadWorkbench().mainloop()
