"""Kaskad Workbench desktop entry point."""
from __future__ import annotations

import sys
from pathlib import Path

_SOURCE_ROOT = Path(__file__).resolve().parents[1]
_SOURCE_PACKAGE = str(_SOURCE_ROOT / "src")
if _SOURCE_PACKAGE not in sys.path:
    sys.path.insert(0, _SOURCE_PACKAGE)

from kaskad_k3.workbench_studio import (  # noqa: E402
    K3WorkbenchResult,
    KaskadWorkbench,
    evaluate_k3_operation,
    main,
)

__all__ = ["K3WorkbenchResult", "KaskadWorkbench", "evaluate_k3_operation", "main"]


if __name__ == "__main__":
    raise SystemExit(main())
