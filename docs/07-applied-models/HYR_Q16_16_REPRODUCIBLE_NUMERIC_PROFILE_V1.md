# HYR Q16.16 reproducible numeric profile v1

**Purpose:** provide an exact-arithmetic review surface for fixed-point engine values.  
**Status:** validation profile; this document does not prove that every HYR subsystem uses identical conversion or rounding semantics.

## Representation

For scale S = 2^16 = 65,536, a signed raw integer r denotes the rational value x = r / S. The raw integer is authoritative. Decimal strings and floating-point values are presentation/conversion inputs only; never serialize a host float as the canonical simulation state.

Reference values:

| Rational value | Exact raw integer |
|---:|---:|
| 0 | 0 |
| 1/2 | 32,768 |
| 1 | 65,536 |
| 3/2 | 98,304 |
| 2 | 131,072 |
| -1/2 | -32,768 |
| -1 | -65,536 |
| -3/2 | -98,304 |

## Exact operation identities

For raw values a,b:

- addition: raw(a+b) = a+b, after checked range validation;
- subtraction: raw(a-b) = a-b, after checked range validation;
- multiplication: the exact numerator is ab, and rescaling divides by S;
- division: the exact rational raw result is aS/b, with b not equal to zero.

The rescaling rule (truncate, floor, ties-away or ties-to-even) must be explicitly chosen by the owning runtime contract. A test must never accept multiple rounding policies silently. Use a widened intermediate and reject overflow before committing a simulation update.

## Properties to test

1. Zero and unit identities over the supported domain.
2. Addition/subtraction inverse when both operations remain in range.
3. Multiplication symmetry.
4. Integer scaling agrees with exact rational arithmetic.
5. Division rejects zero and records its exact quotient/remainder.
6. Boundary inputs reject overflow without partially mutating state.
7. Serialization stores the raw integer and schema version, not decimal formatting.
8. Cross-platform fixtures produce byte-identical canonical state digests.

## Reference oracle

The exact oracle is an integer/rational calculation over arbitrary-precision integers. The oracle reports the exact numerator, denominator, chosen rounding rule, rounded raw result and residual error separately. It does not infer a target's hardware performance or prove universal correctness from a finite sample.

## Integration gate

Before a HYR module adopts this profile, record its actual width, signed range, intermediate width, rounding rule and overflow behavior. The Q16.16 label alone is not a complete numeric contract.
