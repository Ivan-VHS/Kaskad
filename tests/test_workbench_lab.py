from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "desktop"))

from workbench_lab import evaluate_sheet_formula, matrix_operation, parse_matrix


class WorksheetFormulaTests(unittest.TestCase):
    def test_references_and_binary_operations(self):
        cells = {"A1": "2", "B1": "3"}
        self.assertEqual(evaluate_sheet_formula("=A1", cells), "2")
        self.assertEqual(evaluate_sheet_formula("=A1+B1", cells), "5")
        self.assertEqual(evaluate_sheet_formula("=A1-B1", cells), "-1")
        self.assertEqual(evaluate_sheet_formula("=A1*B1", cells), "6")

    def test_sum_and_product_ranges(self):
        cells = {"A1": "2", "B1": "3", "A2": "4", "B2": "5"}
        self.assertEqual(evaluate_sheet_formula("=SUM(A1:B2)", cells), "14")
        self.assertEqual(evaluate_sheet_formula("=PRODUCT(A1:B2)", cells), "120")

    def test_cycles_and_bad_references_fail(self):
        with self.assertRaises(ValueError):
            evaluate_sheet_formula("=A1", {"A1": "=B1", "B1": "=A1"})
        with self.assertRaises(ValueError):
            evaluate_sheet_formula("=M1", {})

    def test_arbitrary_code_is_not_a_formula(self):
        with self.assertRaises(ValueError):
            evaluate_sheet_formula("=__import__('os').system('whoami')", {})


class MatrixOperationTests(unittest.TestCase):
    def test_exact_product(self):
        a, b = parse_matrix("1, 2\n3, 4"), parse_matrix("5, 6\n7, 8")
        self.assertEqual(matrix_operation(a, "multiply", b), [[19, 22], [43, 50]])

    def test_transpose_and_determinant(self):
        a = [[1, 2], [3, 4]]
        self.assertEqual(matrix_operation(a, "transpose"), [[1, 3], [2, 4]])
        self.assertEqual(matrix_operation(a, "determinant"), [[-2]])

    def test_invalid_dimensions_fail(self):
        with self.assertRaises(ValueError):
            parse_matrix("1, 2\n3")
        with self.assertRaises(ValueError):
            matrix_operation([[1, 2]], "multiply", [[1, 2]])


if __name__ == "__main__":
    unittest.main()
