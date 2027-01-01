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

## Additional Q16.16 consumers

The runtime expansion exercises Q16.16 in particle velocity/gravity, camera position/zoom/deadzone, combat geometry/pushback and the existing world transform path. Each consumer must use widened intermediates and reject an overflowing multi-tick update without committing partial state.

Add exact reference vectors for:
- particle position integration at tick rates 30, 60 and 120, including negative gravity;
- camera viewport-fit zoom with zero span, maximum span and inverted bounds;
- hitbox/hurtbox edge-touching, overlap by one raw unit and maximum signed coordinates;
- symmetric pushbox correction for equal and unequal body widths.

Keep signed rounding policy explicit. Do not compare only floating-point formatted values; compare raw integer state and canonical digests.
