"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

import sys
from pathlib import Path

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
_SOURCE_PACKAGE = str(_SOURCE_ROOT / "src")
if _SOURCE_PACKAGE not in sys.path:
    sys.path.insert(0, _SOURCE_PACKAGE)

from kaskad_k3 import format_k3, parse_k3, to_groups  # noqa: E402
from kaskad_k3.workbench_studio import (  # noqa: E402
    K3WorkbenchResult,
    KaskadWorkbench,
    evaluate_k3_operation as _evaluate_k3_operation,
    main,
)


def evaluate_k3_operation(left: str, right: str, operation: str) -> dict[str, str]:
    """Keep the legacy desktop result shape over the canonical K3 engine."""
    if not isinstance(left, str) or not isinstance(right, str):
        raise TypeError("both K3 operands must be text")
    if not left.strip() or not right.strip():
        raise ValueError("both K3 operands are required")
    if operation not in {"add", "subtract", "multiply", "compare"}:
        raise ValueError(f"Unsupported operation: {operation!r}")

    record: K3WorkbenchResult = _evaluate_k3_operation(left, right, operation)
    if operation == "compare":
        result_word = {-1: "<", 0: "=", 1: ">"}[record.comparison]
    else:
        result_word = record.result_text

    round_trip = parse_k3(format_k3(record.result_value)) == record.result_value
    details = "\n".join(
        (
            f"Left groups: {list(to_groups(record.left_value))}",
            f"Right groups: {list(to_groups(record.right_value))}",
            f"Result groups: {list(record.groups)}",
            f"Round-trip:     {'PASS' if round_trip else 'FAIL'}",
        )
    )
    return {"result_word": result_word, "details": details}


__all__ = [
    "K3WorkbenchResult",
    "KaskadWorkbench",
    "evaluate_k3_operation",
    "main",
]


if __name__ == "__main__":
    raise SystemExit(main())
