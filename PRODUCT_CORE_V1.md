# Kaskad — Exact Base-1000 Research and Arithmetic Core

**Document type:** Product Core contract v1  
**Status:** Research and implementation architecture. Mathematical claims remain classified by their proof status and stated assumptions.

## Signature feature

Kaskad's defining feature is an **exact finite base-1000 number system** with a reproducible reference implementation and a research corpus that separates formal results from computational evidence.

For the positional object
`N = Σ aᵢ · 1000ⁱ`, the coefficients and their order are the canonical data. The symbol `k` is a group separator, not a multiplication sign.

## Canonical product flow

1. Parse a finite base-1000 representation into a canonical coefficient sequence.
2. Validate sign, coefficient range, length and normalization rules.
3. Apply exact arithmetic and algebraic operations using integer semantics.
4. Compare results against independently constructed reference vectors.
5. Record computational experiments with inputs, algorithm versions and reproducible outputs.
6. Attach each research statement to its assumptions, proof obligations, proof artifact or bounded computational evidence.

## One mathematical core

- **Canonical representation:** owns coefficient ordering, normalization and serialization rules.
- **Exact arithmetic:** owns addition, subtraction, multiplication, division/remainder where defined, comparison and conversion.
- **Python reference implementation:** is the behavioral reference for finite arithmetic and test-vector generation.
- **Native C/C++ components:** are optimized implementations of the same semantics, not alternate definitions of the number system.
- **Research corpus:** owns definitions, hypotheses, proofs, counterexamples, citations and status labels.
- **Experiment tools:** consume canonical inputs and emit reproducible evidence; they do not silently promote conjectures to theorems.

## Integration rules

- Do not use floating-point arithmetic for exact integer/radix operations.
- Normalize representations at explicit boundaries and preserve round-trip serialization.
- Define overflow, negative values, division and exceptional cases before optimizing them.
- Cross-check native implementations against the reference implementation with property and differential tests.
- Separate a theorem's proof from a finite test, simulation or numerical observation.
- Reuse the canonical coefficient model instead of maintaining parallel numeric representations.

## Acceptance gates

- Arithmetic results are exact and stable across supported implementations.
- Parse/serialize round trips preserve canonical values.
- Carry, borrow, sign, zero, large coefficient sequences and boundary lengths have dedicated fixtures.
- Native and Python implementations pass differential and property-based tests over documented ranges.
- Every research claim carries a status: definition, conjecture, proposed statement, proof, reviewed result or computational evidence.
- Experiments record enough metadata to be independently reproduced.

## Product boundary

Kaskad is an exact finite arithmetic and mathematical research system. Computational confirmation over a finite domain does not establish an unrestricted theorem; research extensions remain subordinate to clearly defined assumptions and proof obligations.
