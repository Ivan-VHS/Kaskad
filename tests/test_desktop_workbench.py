from __future__ import annotations

import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "desktop"))

from workbench_studio import evaluate_k3_operation  # noqa: E402


class KaskadWorkbenchOperationTests(unittest.TestCase):
    def test_exact_addition_and_round_trip_are_reported(self) -> None:
        result = evaluate_k3_operation("1k", "1", "add")
        self.assertEqual(result.result_text, "1k1")
        self.assertEqual(result.result_value, 1001)
        self.assertEqual(result.depth, 1)

    def test_subtraction_and_multiplication_use_canonical_core(self) -> None:
        difference = evaluate_k3_operation("1k1", "999", "subtract")
        product = evaluate_k3_operation("2k", "3", "multiply")
        self.assertEqual(difference.result_text, "2")
        self.assertEqual(product.result_text, "6k")
        self.assertEqual(product.result_value, 6000)

    def test_compare_shows_both_operand_representations(self) -> None:
        result = evaluate_k3_operation("1k1", "999", "compare")
        self.assertEqual(result.result_text, "1k1 > 999")
        self.assertEqual(result.comparison, 1)
        self.assertEqual(result.left_value, 1001)
        self.assertEqual(result.right_value, 999)

    def test_empty_and_oversized_operands_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "both K3 operands are required"):
            evaluate_k3_operation("", "1", "add")
        with self.assertRaisesRegex(ValueError, "120 characters"):
            evaluate_k3_operation("1" * 121, "1", "add")

    def test_unknown_operation_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unsupported operation"):
            evaluate_k3_operation("1", "1", "divide")


if __name__ == "__main__":
    unittest.main()
