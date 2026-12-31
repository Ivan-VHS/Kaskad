from fractions import Fraction
import unittest

import kaskad_k3
from kaskad_k3.minkowski_factory import (
    AffineQuadraticFamily,
    DiagonalMetricBox,
    MinkowskiFactoryError,
    SignSpectrum,
    inertia_signature,
    minkowski_interval_exact,
)


class MinkowskiFactoryTests(unittest.TestCase):
    def test_exact_minkowski_timelike_null_and_spacelike_examples(self):
        self.assertEqual(minkowski_interval_exact(10, [3, 4, 0]), Fraction(75))
        self.assertEqual(minkowski_interval_exact(5, [3, 4, 0]), Fraction(0))
        self.assertEqual(minkowski_interval_exact(3, [4, 0, 0]), Fraction(-7))

    def test_rejects_float_and_boolean_inputs(self):
        with self.assertRaises(MinkowskiFactoryError):
            minkowski_interval_exact(1.0, [0, 0, 0])
        with self.assertRaises(MinkowskiFactoryError):
            minkowski_interval_exact(True, [0, 0, 0])

    def test_rejects_wrong_spatial_dimension(self):
        with self.assertRaises(MinkowskiFactoryError):
            minkowski_interval_exact(1, [0, 0])

    def test_affine_family_all_three_signs(self):
        family = AffineQuadraticFamily(
            base=[[0, 0], [0, -1]],
            directions=[[[1, 0], [0, 0]]],
            bounds=[["1/2", 2]],
        )
        result = family.sign_spectrum([1, 1])
        self.assertEqual(result.signs, frozenset({"-", "0", "+"}))
        self.assertEqual((result.minimum, result.maximum), (Fraction(-1, 2), Fraction(1)))
        self.assertEqual(result.marker, "?")

    def test_single_sign_and_positive_null_spectra(self):
        positive = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[["1/2", 2]]
        ).sign_spectrum([1])
        positive_with_zero = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[[0, 2]]
        ).sign_spectrum([1])
        negative = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[[-2, -1]]
        ).sign_spectrum([1])
        zero = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[[0, 0]]
        ).sign_spectrum([1])
        self.assertEqual(positive.signs, frozenset({"+"}))
        self.assertEqual(positive_with_zero.signs, frozenset({"0", "+"}))
        self.assertEqual(negative.signs, frozenset({"-"}))
        self.assertEqual(zero.signs, frozenset({"0"}))

    def test_negative_with_zero_spectrum(self):
        result = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[[-2, 0]]
        ).sign_spectrum([1])
        self.assertEqual(result.signs, frozenset({"-", "0"}))

    def test_connected_box_cannot_produce_only_negative_and_positive(self):
        family = AffineQuadraticFamily(
            base=[[0]], directions=[[[1]]], bounds=[[-1, 1]]
        )
        self.assertEqual(family.sign_spectrum([1]).signs, frozenset({"-", "0", "+"}))

    def test_affine_evaluation_checks_parameter_bounds(self):
        family = AffineQuadraticFamily(
            base=[[1]], directions=[[[1]]], bounds=[[0, 2]]
        )
        self.assertEqual(family.evaluate([1]), ((Fraction(2),),))
        with self.assertRaises(MinkowskiFactoryError):
            family.evaluate([3])

    def test_diagonal_signature_spectrum_for_minkowski_family(self):
        family = DiagonalMetricBox([["1/2", 2], [-1, -1], [-1, -1], [-1, -1]])
        self.assertEqual(family.signature_spectrum(), frozenset({(1, 3, 0)}))

    def test_signature_transition_through_degeneracy(self):
        family = DiagonalMetricBox([[0, 2], [-1, -1], [-1, -1], [-1, -1]])
        self.assertEqual(family.signature_spectrum(), frozenset({(1, 3, 0), (0, 3, 1)}))

    def test_signature_spectrum_includes_negative_definite_side(self):
        family = DiagonalMetricBox([[-1, 1], [-1, -1], [-1, -1], [-1, -1]])
        self.assertEqual(
            family.signature_spectrum(),
            frozenset({(1, 3, 0), (0, 3, 1), (0, 4, 0)}),
        )

    def test_signature_spectrum_uses_bounded_state_space(self):
        family = DiagonalMetricBox([[-1, 1] for _ in range(32)])
        signatures = family.signature_spectrum()
        self.assertEqual(len(signatures), (32 + 1) * (32 + 2) // 2)
        self.assertIn((32, 0, 0), signatures)
        self.assertIn((0, 32, 0), signatures)
        self.assertIn((0, 0, 32), signatures)

    def test_diagonal_box_sign_spectrum_is_exact(self):
        family = DiagonalMetricBox([[0, 2], [-1, -1]])
        result = family.sign_spectrum([1, 1])
        self.assertEqual(result.signs, frozenset({"-", "0", "+"}))
        self.assertEqual((result.minimum, result.maximum), (Fraction(-1), Fraction(1)))

    def test_concrete_inertia_for_diagonal_matrix(self):
        self.assertEqual(inertia_signature([[1, 0, 0], [0, -2, 0], [0, 0, 0]]), (1, 1, 1))

    def test_concrete_inertia_for_off_diagonal_block(self):
        self.assertEqual(inertia_signature([[0, 1], [1, 0]]), (1, 1, 0))

    def test_concrete_inertia_with_mixed_pivots(self):
        matrix = [[0, 1, 0], [1, 0, 0], [0, 0, 3]]
        self.assertEqual(inertia_signature(matrix), (2, 1, 0))

    def test_two_by_two_pivot_with_coupled_residual(self):
        matrix = [[0, 1, 2], [1, 0, 3], [2, 3, 0]]
        self.assertEqual(inertia_signature(matrix), (1, 2, 0))

    def test_public_package_exports(self):
        self.assertIs(kaskad_k3.AffineQuadraticFamily, AffineQuadraticFamily)
        self.assertIs(kaskad_k3.DiagonalMetricBox, DiagonalMetricBox)
        self.assertIs(kaskad_k3.SignSpectrum, SignSpectrum)
        self.assertIs(kaskad_k3.inertia_signature, inertia_signature)
        self.assertIs(kaskad_k3.minkowski_interval_exact, minkowski_interval_exact)

    def test_inertia_rejects_asymmetric_matrix(self):
        with self.assertRaises(MinkowskiFactoryError):
            inertia_signature([[1, 2], [0, 1]])

    def test_rejects_reversed_parameter_bounds(self):
        with self.assertRaises(MinkowskiFactoryError):
            AffineQuadraticFamily(base=[[1]], directions=[[[1]]], bounds=[[2, 1]])


if __name__ == "__main__":
    unittest.main()
