# DAK Shell integration contract

**Repository:** `Ivan-VHS/Kaskad`
**Status:** scoped integration contract added on the DAK Shell cross-platform feature branch; runtime adapter acceptance remains tied to the evidence listed below.

## Contribution

**Role:** exact-numeric-contract-fixtures.

**Surface:** Token compiler and cross-platform numeric format verification.

## Exposed capability scope

- Canonical finite K3 integer fixtures
- Exact signed-int64 parsing/formatting cases
- Deterministic numeric golden vectors for adapter tests

**Platform scope:** Build-host independent fixtures.

**Authority model:** read-only fixture consumption.

## Verification commands

```sh
reaper src/reaper/k3_radix_arithmetic.rpr
reaper src/reaper/k3_radix_arithmetic_tests.rpr
```

## Explicit non-goals

- Finite fixtures are not a general mathematical proof
- No arbitrary precision promise from an int64 adapter
- No UI or rendering ownership

## Integration rule

DAK Shell consumes only a versioned public contract and a host adapter that has passed its own tests. This document does not claim that an unfinished adapter, platform port, runtime integration or release artifact already exists. Update this contract together with implementation and test evidence when the exposed scope changes.