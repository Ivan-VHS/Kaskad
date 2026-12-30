# Kaskad migration receipt — right-zero word operation v1

**Status:** PARTIAL — Reaper implementation and source-level regression fixture added.
**Canonical target:** `reaper/right_zero_words.rpr`
**Compatibility source retained:** `src/kaskad_k3/right_zero_words.py`
**Reason for retention:** the public Python package accepts immutable tuples, exposes generic type annotations, and tests object identity. The current Reaper value model represents finite words as lists and the Reaper test surface does not expose Python-style object-identity assertions.

## Ported behavior

The pure operation (u \,\blacktriangledown\, v = v) is implemented in Reaper. It returns the right operand without concatenating, normalizing, reversing, or inspecting either sequence. Reaper-level fixtures cover empty words, heterogeneous/nested tokens, right projection, associativity, idempotence, and left-translation independence.

## Not yet migrated

- Python tuple acceptance and the public `Word` type alias.
- Python package export wiring and downstream callers.
- Differential execution against the Python reference implementation.
- Removal of the Python module and Python test.

## Retirement gate

Do not remove the compatibility source until the Reaper runtime test is run in CI, all supported callers use the Reaper module or a versioned adapter, and the public API's tuple/list compatibility decision is recorded. This receipt does not claim full module replacement.
