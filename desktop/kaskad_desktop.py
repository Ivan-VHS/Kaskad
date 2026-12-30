"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

from pathlib import Path
import sys

_SOURCE_ROOT = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(_SOURCE_ROOT / "src"))
sys.path.insert(0, str(_SOURCE_ROOT / "design-system"))

from workbench_studio import (  # noqa: E402
    KaskadWorkbench,
    evaluate_k3_operation as _evaluate_k3_operation,
)


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, object]:
    """Compatibility adapter returning the stable desktop-test report shape."""
    if not isinstance(left, str) or not isinstance(right, str) or not left.strip() or not right.strip():
        raise ValueError("both K3 operands are required.")
    try:
        result = _evaluate_k3_operation(left, right, operation)
    except ValueError as error:
        if "Unsupported K3 operation" in str(error):
            raise ValueError(f"Unsupported operation: {operation!r}") from error
        raise
    relation = result.comparison
    result_word = (
        {-1: "<", 0: "=", 1: ">"}[relation]
        if operation == "compare" and relation is not None
        else result.result_text
    )
    from kaskad_k3 import format_k3, parse_k3, to_groups

    left_groups = tuple(to_groups(result.left_value))
    right_groups = tuple(to_groups(result.right_value))
    round_trip = parse_k3(format_k3(result.result_value)) == result.result_value
    details = "\n".join((
        f"Left groups:      {left_groups}",
        f"Right groups:     {right_groups}",
        f"Result groups:    {result.groups}",
        f"Round-trip:     {'PASS' if round_trip else 'FAIL'}",
    ))
    if not round_trip:
        raise ArithmeticError("K3 canonical serialization failed its round-trip check.")
    return {
        "operation": operation,
        "result_word": result_word,
        "details": details,
        "left_value": result.left_value,
        "right_value": result.right_value,
        "result_value": result.result_value,
        "groups": result.groups,
        "depth": result.depth,
        "valuation": result.valuation,
        "comparison": result.comparison,
    }


if __name__ == "__main__":
    KaskadWorkbench().mainloop()
