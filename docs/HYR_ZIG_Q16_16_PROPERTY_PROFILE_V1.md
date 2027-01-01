# HYR Zig Q16.16 arithmetic property profile

**Task:** `2027-01-01-hyr-zig-native-profile`  
**Owner role:** Kaskad — exact arithmetic, mathematical invariants and reproducible evidence.

## Fixed-point model

For signed raw integer (r), the represented value is (r / 65{,}536). Operations must state overflow and rounding behavior. The HYR Zig conformance module currently specifies:

- addition and subtraction saturate to the signed 32-bit range;
- multiplication computes a signed 64-bit product, divides by 65,536 and truncates toward zero;
- division scales the numerator by 65,536, truncates toward zero and rejects a zero denominator;
- no operation wraps or depends on floating-point rounding mode.

## Geometric invariant

AABB contact is present only when both axis overlaps are strictly positive. The minimum overlap chooses the contact axis; equal penetration chooses X. Extents must be positive. Center subtraction and half-extent addition are evaluated in a wider signed type.

## Required properties

Test saturation at both signed limits, sign symmetry, division by zero, truncation around negative fractions, touching edges, equal-axis ties and maximum representable coordinates. Cross-check any claimed equivalence against the authoritative C17 implementation using identical raw inputs.

The current Zig tests cover baseline boundary cases; they are not a proof over all 32-bit inputs and no formal theorem is claimed.
