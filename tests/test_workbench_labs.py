from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from kaskad_k3.labs import (
    K3LabError, Worksheet, build_plot_points, export_csv, import_csv,
    load_worksheet, matrix_add, matrix_determinant, matrix_multiply,
    matrix_transpose, save_worksheet,
)


class WorksheetTests(unittest.TestCase):
    def test_closed_formula_arithmetic_and_ranges(self) -> None:
        sheet = Worksheet({"A1": "1k", "B1": "2", "C1": "=A1+B1",
                           "A2": "3", "B2": "4", "C2": "=PRODUCT(A1:B2)",
                           "D1": "=SUM(A1:C2)"})
        self.assertEqual(sheet.evaluate_cell("C1"), "1k2")
        self.assertEqual(sheet.evaluate_cell("C2"), "24k")
        self.assertEqual(sheet.evaluate_cell("D1"), "1k2k9")

    def test_blank_cells_are_zero(self) -> None:
        sheet = Worksheet({"A1": "=SUM(A1:B2)"}) if False else Worksheet()
        self.assertEqual(sheet.evaluate_cell("L20"), "0")
        sheet.set_cell("A1", "2")
        sheet.set_cell("B1", "=A1*L20")
        self.assertEqual(sheet.evaluate_cell("B1"), "0")

    def test_circular_reference_is_rejected(self) -> None:
        with self.assertRaisesRegex(K3LabError, "Circular"):
            Worksheet({"A1": "=B1", "B1": "=A1"}).evaluate_all()

    def test_unsupported_formula_is_rejected(self) -> None:
        for formula in ("=__import__('os')", "=A1/ B1", "=SUM(A1)", "=A21"):
            with self.subTest(formula=formula):
                with self.assertRaises(K3LabError):
                    Worksheet({"A1": formula}).evaluate_all()

    def test_cell_and_sheet_bounds(self) -> None:
        with self.assertRaises(K3LabError):
            Worksheet({"M1": "1"})
        with self.assertRaises(K3LabError):
            Worksheet({"A1": "1" * 129})
        with self.assertRaises(K3LabError):
            Worksheet({"A1": "=A2", "A2": "=A1"}).evaluate_all()

    def test_versioned_atomic_roundtrip(self) -> None:
        sheet = Worksheet({"A1": "1k", "B1": "=A1+1"})
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "test.kwsheet.json"
            save_worksheet(sheet, path)
            loaded = load_worksheet(path)
            self.assertEqual(loaded.cells, sheet.cells)
            self.assertEqual(loaded.evaluate_cell("B1"), "1k1")

    def test_csv_roundtrip_keeps_source_inputs(self) -> None:
        sheet = Worksheet({"A1": "1", "B1": "=A1+2"})
        loaded = import_csv(export_csv(sheet))
        self.assertEqual(loaded.cells, sheet.cells)
        self.assertEqual(loaded.evaluate_cell("B1"), "3")


class MatrixLabTests(unittest.TestCase):
    def test_addition(self) -> None:
        self.assertEqual(matrix_add([["1", "2"]], [["3", "4"]]), [["4", "6"]])

    def test_multiplication(self) -> None:
        self.assertEqual(matrix_multiply([["1", "2"], ["3", "4"]],
                                         [["5"], ["6"]]), [["17"], ["39"]])

    def test_transpose(self) -> None:
        self.assertEqual(matrix_transpose([["1", "2", "3"], ["4", "5", "6"]]),
                         [["1", "4"], ["2", "5"], ["3", "6"]])

    def test_determinant(self) -> None:
        self.assertEqual(matrix_determinant([["1", "2"], ["3", "4"]]), "-2")
        self.assertEqual(matrix_determinant([["1", "2", "3"], ["0", "1", "4"], ["5", "6", "0"]]), "1")

    def test_shape_and_size_errors_are_explicit(self) -> None:
        with self.assertRaisesRegex(K3LabError, "equal dimensions"):
            matrix_add([["1"]], [["1", "2"]])
        with self.assertRaisesRegex(K3LabError, "left columns"):
            matrix_multiply([["1", "2"]], [["1"]])
        with self.assertRaisesRegex(K3LabError, "square"):
            matrix_determinant([["1", "2"]])


class PlotStudioTests(unittest.TestCase):
    def test_plot_points_preserve_exact_source_values(self) -> None:
        points = build_plot_points(["1", "1k", "-2"])
        self.assertEqual([point.exact_value for point in points], [1, 1000, -2])
        self.assertEqual([point.source_value for point in points], ["1", "1k", "-2"])

    def test_plot_limits_and_invalid_numbers(self) -> None:
        with self.assertRaises(K3LabError):
            build_plot_points(["1"])
        with self.assertRaises(K3LabError):
            build_plot_points(["1", "x"])


if __name__ == "__main__":
    unittest.main()
