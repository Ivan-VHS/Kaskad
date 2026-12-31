"""Exact sign analysis for bounded families of symmetric quadratic forms.

This is an applied Kaskad model; it does not alter K3 radix-1000 semantics.
Public numeric inputs are exact integers, Fractions, or rational strings.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Sequence

Sign = str
NEGATIVE: Sign = "-"
ZERO: Sign = "0"
POSITIVE: Sign = "+"
_ALL_SIGNS = frozenset({NEGATIVE, ZERO, POSITIVE})
_MAX_DIMENSION = 64


class MinkowskiFactoryError(ValueError):
    """Raised when a metric family or query violates its mathematical contract."""


def _rational(value: object, name: str) -> Fraction:
    if isinstance(value, bool):
        raise MinkowskiFactoryError(f"{name} must not be boolean")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError) as exc:
            raise MinkowskiFactoryError(f"{name} must be an exact rational value") from exc
    raise MinkowskiFactoryError(
        f"{name} must be int, Fraction, or a rational string; floats are rejected"
    )


def _vector(values: Sequence[object], dimension: int, name: str = "vector") -> tuple[Fraction, ...]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence):
        raise MinkowskiFactoryError(f"{name} must be a sequence")
    if len(values) != dimension:
        raise MinkowskiFactoryError(f"{name} dimension must be {dimension}")
    return tuple(_rational(value, f"{name}[{index}]") for index, value in enumerate(values))


def _matrix(values: Sequence[Sequence[object]], name: str = "matrix") -> tuple[tuple[Fraction, ...], ...]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence) or not values:
        raise MinkowskiFactoryError(f"{name} must be a non-empty square matrix")
    dimension = len(values)
    if dimension > _MAX_DIMENSION:
        raise MinkowskiFactoryError(f"{name} dimension exceeds {_MAX_DIMENSION}")
    rows: list[tuple[Fraction, ...]] = []
    for row_index, row in enumerate(values):
        if isinstance(row, (str, bytes)) or not isinstance(row, Sequence) or len(row) != dimension:
            raise MinkowskiFactoryError(f"{name} must be square")
        rows.append(tuple(_rational(value, f"{name}[{row_index}]") for value in row))
    result = tuple(rows)
    for i in range(dimension):
        for j in range(i + 1, dimension):
            if result[i][j] != result[j][i]:
                raise MinkowskiFactoryError(f"{name} must be symmetric")
    return result


def _bounds(values: Sequence[Sequence[object]], expected: int, name: str = "bounds") -> tuple[tuple[Fraction, Fraction], ...]:
    if isinstance(values, (str, bytes)) or not isinstance(values, Sequence) or len(values) != expected:
        raise MinkowskiFactoryError(f"{name} must contain exactly {expected} closed intervals")
    result: list[tuple[Fraction, Fraction]] = []
    for index, pair in enumerate(values):
        if isinstance(pair, (str, bytes)) or not isinstance(pair, Sequence) or len(pair) != 2:
            raise MinkowskiFactoryError(f"{name}[{index}] must be a (lower, upper) pair")
        lower = _rational(pair[0], f"{name}[{index}].lower")
        upper = _rational(pair[1], f"{name}[{index}].upper")
        if lower > upper:
            raise MinkowskiFactoryError(f"{name}[{index}] lower bound exceeds upper bound")
        result.append((lower, upper))
    return tuple(result)


def _quadratic_value(matrix: tuple[tuple[Fraction, ...], ...], vector: tuple[Fraction, ...]) -> Fraction:
    return sum(
        vector[i] * matrix[i][j] * vector[j]
        for i in range(len(vector))
        for j in range(len(vector))
    )


def _interval_signs(lower: Fraction, upper: Fraction) -> frozenset[Sign]:
    if lower > 0:
        return frozenset({POSITIVE})
    if upper < 0:
        return frozenset({NEGATIVE})
    if lower == 0 and upper == 0:
        return frozenset({ZERO})
    if lower == 0:
        return frozenset({ZERO, POSITIVE})
    if upper == 0:
        return frozenset({NEGATIVE, ZERO})
    return _ALL_SIGNS


@dataclass(frozen=True, slots=True)
class SignSpectrum:
    """Exact set of signs attained by a quadratic form over its parameter domain."""

    signs: frozenset[Sign]
    minimum: Fraction
    maximum: Fraction

    def __post_init__(self) -> None:
        if not self.signs or not self.signs.issubset(_ALL_SIGNS):
            raise MinkowskiFactoryError("signs must be a non-empty subset of {'-', '0', '+'}")
        if self.minimum > self.maximum:
            raise MinkowskiFactoryError("minimum must not exceed maximum")

    @property
    def marker(self) -> Sign:
        """Return a single sign, or '?' when the family does not determine one."""
        return next(iter(self.signs)) if len(self.signs) == 1 else "?"

    @property
    def notation(self) -> str:
        order = (NEGATIVE, ZERO, POSITIVE)
        return "{" + ", ".join(sign for sign in order if sign in self.signs) + "}"


@dataclass(frozen=True, slots=True)
class AffineQuadraticFamily:
    """G(λ) = G0 + Σ λᵢHᵢ on a closed rational parameter box.

    For a fixed vector v, vᵀG(λ)v is affine in λ. Its exact extrema occur
    at parameter-box endpoints. The box is connected, so a sign set
    containing both strict signs must also contain zero.
    """

    base: Sequence[Sequence[object]]
    directions: Sequence[Sequence[Sequence[object]]]
    bounds: Sequence[Sequence[object]]

    def __post_init__(self) -> None:
        base = _matrix(self.base, "base")
        dimension = len(base)
        directions = tuple(_matrix(item, f"directions[{index}]") for index, item in enumerate(self.directions))
        if any(len(item) != dimension for item in directions):
            raise MinkowskiFactoryError("all direction matrices must match the base dimension")
        bounds = _bounds(self.bounds, len(directions))
        object.__setattr__(self, "base", base)
        object.__setattr__(self, "directions", directions)
        object.__setattr__(self, "bounds", bounds)

    @property
    def dimension(self) -> int:
        return len(self.base)

    def evaluate(self, parameters: Sequence[object]) -> tuple[tuple[Fraction, ...], ...]:
        values = _vector(parameters, len(self.directions), "parameters")
        for index, (value, (lower, upper)) in enumerate(zip(values, self.bounds)):
            if not lower <= value <= upper:
                raise MinkowskiFactoryError(f"parameters[{index}] lies outside its closed interval")
        return tuple(
            tuple(
                self.base[i][j] + sum(values[k] * self.directions[k][i][j] for k in range(len(values)))
                for j in range(self.dimension)
            )
            for i in range(self.dimension)
        )

    def quadratic_range(self, vector: Sequence[object]) -> tuple[Fraction, Fraction]:
        v = _vector(vector, self.dimension)
        constant = _quadratic_value(self.base, v)
        lower = upper = constant
        for direction, (parameter_lower, parameter_upper) in zip(self.directions, self.bounds):
            coefficient = _quadratic_value(direction, v)
            endpoint_a = coefficient * parameter_lower
            endpoint_b = coefficient * parameter_upper
            lower += min(endpoint_a, endpoint_b)
            upper += max(endpoint_a, endpoint_b)
        return lower, upper

    def sign_spectrum(self, vector: Sequence[object]) -> SignSpectrum:
        lower, upper = self.quadratic_range(vector)
        return SignSpectrum(_interval_signs(lower, upper), lower, upper)


@dataclass(frozen=True, slots=True)
class DiagonalMetricBox:
    """Diagonal forms with independently varying rational coefficients.

    The exact signature spectrum is computed by dynamic programming over
    attainable per-coordinate signs; the state count is O(n²), not 3ⁿ.
    """

    coefficient_bounds: Sequence[Sequence[object]]

    def __post_init__(self) -> None:
        if isinstance(self.coefficient_bounds, (str, bytes)) or not isinstance(self.coefficient_bounds, Sequence) or not self.coefficient_bounds:
            raise MinkowskiFactoryError("coefficient_bounds must be non-empty")
        if len(self.coefficient_bounds) > _MAX_DIMENSION:
            raise MinkowskiFactoryError(f"dimension exceeds {_MAX_DIMENSION}")
        normalized = _bounds(self.coefficient_bounds, len(self.coefficient_bounds), "coefficient_bounds")
        object.__setattr__(self, "coefficient_bounds", normalized)

    @property
    def dimension(self) -> int:
        return len(self.coefficient_bounds)

    def evaluate(self, coefficients: Sequence[object]) -> tuple[tuple[Fraction, ...], ...]:
        values = _vector(coefficients, self.dimension, "coefficients")
        for index, (value, (lower, upper)) in enumerate(zip(values, self.coefficient_bounds)):
            if not lower <= value <= upper:
                raise MinkowskiFactoryError(f"coefficients[{index}] lies outside its closed interval")
        return tuple(
            tuple(values[i] if i == j else Fraction(0) for j in range(self.dimension))
            for i in range(self.dimension)
        )

    def quadratic_range(self, vector: Sequence[object]) -> tuple[Fraction, Fraction]:
        v = _vector(vector, self.dimension)
        lower = Fraction(0)
        upper = Fraction(0)
        for component, (coefficient_lower, coefficient_upper) in zip(v, self.coefficient_bounds):
            weight = component * component
            lower += min(coefficient_lower * weight, coefficient_upper * weight)
            upper += max(coefficient_lower * weight, coefficient_upper * weight)
        return lower, upper

    def sign_spectrum(self, vector: Sequence[object]) -> SignSpectrum:
        lower, upper = self.quadratic_range(vector)
        return SignSpectrum(_interval_signs(lower, upper), lower, upper)

    def signature_spectrum(self) -> frozenset[tuple[int, int, int]]:
        """Return all attainable (positive, negative, zero) inertia triples."""
        signatures: set[tuple[int, int, int]] = {(0, 0, 0)}
        for lower, upper in self.coefficient_bounds:
            attainable = _interval_signs(lower, upper)
            updated: set[tuple[int, int, int]] = set()
            for positive, negative, zero in signatures:
                for sign in attainable:
                    updated.add((
                        positive + (sign == POSITIVE),
                        negative + (sign == NEGATIVE),
                        zero + (sign == ZERO),
                    ))
            signatures = updated
        return frozenset(signatures)


def inertia_signature(matrix: Sequence[Sequence[object]]) -> tuple[int, int, int]:
    """Compute exact inertia (p, q, r) of a rational symmetric matrix.

    Symmetric congruence elimination uses 1×1 pivots where possible and
    nonsingular 2×2 off-diagonal blocks otherwise. No floating threshold
    or numerical eigenvalue tolerance is involved.
    """
    source = _matrix(matrix)
    work = [list(row) for row in source]
    size = len(work)
    positive = negative = zero = 0

    def swap_indices(left: int, right: int) -> None:
        if left == right:
            return
        work[left], work[right] = work[right], work[left]
        for row in work:
            row[left], row[right] = row[right], row[left]

    pivot_index = 0
    while pivot_index < size:
        diagonal_pivot = next(
            (index for index in range(pivot_index, size) if work[index][index] != 0),
            None,
        )
        if diagonal_pivot is not None:
            swap_indices(pivot_index, diagonal_pivot)
            pivot = work[pivot_index][pivot_index]
            if pivot > 0:
                positive += 1
            else:
                negative += 1
            for row_index in range(pivot_index + 1, size):
                for column_index in range(pivot_index + 1, size):
                    work[row_index][column_index] -= (
                        work[row_index][pivot_index] * work[pivot_index][column_index] / pivot
                    )
            for index in range(pivot_index + 1, size):
                work[pivot_index][index] = Fraction(0)
                work[index][pivot_index] = Fraction(0)
            pivot_index += 1
            continue

        off_diagonal_pivot: tuple[int, int] | None = None
        for row_index in range(pivot_index, size):
            for column_index in range(row_index + 1, size):
                if work[row_index][column_index] != 0:
                    off_diagonal_pivot = (row_index, column_index)
                    break
            if off_diagonal_pivot is not None:
                break

        if off_diagonal_pivot is None:
            zero += size - pivot_index
            break

        first, second = off_diagonal_pivot
        swap_indices(pivot_index, first)
        swap_indices(pivot_index + 1, second)
        pivot = work[pivot_index][pivot_index + 1]
        positive += 1
        negative += 1
        for row_index in range(pivot_index + 2, size):
            for column_index in range(pivot_index + 2, size):
                correction = (
                    work[pivot_index][row_index] * work[pivot_index + 1][column_index]
                    + work[pivot_index + 1][row_index] * work[pivot_index][column_index]
                ) / pivot
                work[row_index][column_index] -= correction
        for index in range(pivot_index + 2, size):
            work[pivot_index][index] = Fraction(0)
            work[index][pivot_index] = Fraction(0)
            work[pivot_index + 1][index] = Fraction(0)
            work[index][pivot_index + 1] = Fraction(0)
        pivot_index += 2

    return positive, negative, zero


def minkowski_interval_exact(ct: object, spatial: Sequence[object]) -> Fraction:
    """Evaluate (ct)² - x² - y² - z² using exact rational arithmetic."""
    if isinstance(spatial, (str, bytes)) or not isinstance(spatial, Sequence) or len(spatial) != 3:
        raise MinkowskiFactoryError("spatial must contain exactly three coordinates")
    time_component = _rational(ct, "ct")
    coordinates = tuple(_rational(value, f"spatial[{index}]") for index, value in enumerate(spatial))
    return time_component * time_component - sum(value * value for value in coordinates)


__all__ = [
    "AffineQuadraticFamily",
    "DiagonalMetricBox",
    "MinkowskiFactoryError",
    "SignSpectrum",
    "inertia_signature",
    "minkowski_interval_exact",
]
