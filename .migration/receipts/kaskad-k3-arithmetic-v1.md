# Kaskad K3 arithmetic migration receipt v1

**Status:** PARTIAL — the exact radix arithmetic API is represented in Reaper.
**Target:** `reaper/k3_radix_arithmetic.rpr`
**Compatibility source retained:** `src/kaskad_k3/syntax.py`, `src/kaskad_k3/arithmetic.py`

## Ported operations

Canonical K3 parse/format, signed add/subtract/multiply/compare, Euclidean radix division, 1000-adic divisibility depth, Euclidean residue and congruence, exact rational ultrametric distance, least-significant group extraction, coefficient evaluation/normalization/shift, gcd, unit test and extended-Euclid modular inverse. The tests cover radix boundaries, negative values, exact inverse identities and malformed canonical words.

## Representation differences

- Python returns `Fraction` for exact distances; Reaper returns an explicit numerator/denominator map.
- Python tuple/Iterable inputs are represented by Reaper lists.
- Reaper's current `kind(number)` groups integer and float values. The implementation requires finite whole-valued numbers and rejects booleans, but cannot distinguish `1.0` from `1`.
- Reaper collection/resource limits need verification against Python's arbitrary-precision behavior at maximum supported input sizes.

## Not yet migrated

The separate `syntax.py` PAD/RAW parsers and coefficient normalization with all of its detailed exception semantics have not been switched into downstream production exports. This Reaper module includes canonical K3 values and a basic coefficient normalizer; specialized import dialects need their own ports.

## Retirement gate

Keep the Python reference until the Reaper fixture executes in CI, differential vectors match for canonical parsing, formatting, arithmetic, negative Euclidean residues, group extraction and modular inverses, exact-rational conversion is versioned, and Kaskad package callers consume the Reaper module. Do not delete the Python API or imply proof status from successful computation.
