from __future__ import annotations

import unittest

from kaskad_k3.workbench import calculate


class KaskadWorkbenchOperationTests(unittest.TestCase):
    def test_exact_addition_and_round_trip_are_reported(self) -> None:
        result = calculate("1k", "1", "add")
        self.assertEqual(result["summary"], "1k + 1 = 1k1")
        self.assertIn("Round-trip: True", result["details"])

    def test_subtraction_and_multiplication_use_canonical_core(self) -> None:
        difference = calculate("1k1", "999", "subtract")
        product = calculate("2k", "3", "multiply")
        self.assertEqual(difference["summary"], "1k1 - 999 = 2")
        self.assertEqual(product["summary"], "2k × 3 = 6k")

    def test_compare_preserves_both_operand_representations(self) -> None:
        result = calculate("1k1", "999", "compare")
        self.assertEqual(result["summary"], "1k1 > 999")
        self.assertEqual(result["left"], "1k1")
        self.assertEqual(result["right"], "999")
        self.assertIn("Left integer:", result["details"])
        self.assertIn("Right integer:", result["details"])

    def test_empty_and_oversized_operands_are_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "both K3 operands"):
            calculate("", "1", "add")
        with self.assertRaisesRegex(ValueError, "120 characters"):
            calculate("1" * 121, "1", "add")

    def test_unknown_operation_is_rejected(self) -> None:
        with self.assertRaisesRegex(ValueError, "Unsupported operation"):
            calculate("1", "1", "divide")


if __name__ == "__main__":
    unittest.main()
