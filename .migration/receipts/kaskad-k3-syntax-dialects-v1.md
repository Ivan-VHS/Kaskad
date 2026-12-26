# Kaskad K3 syntax-dialect migration receipt v1

**Status:** PARTIAL — K3-PAD import, K3-RAW structural parsing, group extraction and signed coefficient evaluation/normalization are represented in Reaper.
**Target:** `reaper/k3_syntax_dialects.rpr`
**Compatibility source retained:** `src/kaskad_k3/syntax.py`

## Ported

- K3-PAD group grammar: 1..3 decimal digits, leading zeroes allowed within groups, nonzero most-significant group, no empty groups, and terminal `k` required when the least-significant group is zero.
- K3-RAW grammar: unsigned explicit group sequence, canonical decimal group spelling, one-to-three digits per group, retained explicit low zero group, and no terminal separator.
- Least-significant-first group extraction and exact signed coefficient evaluation/normalization through canonical K3 formatting.

## Known gaps

- The Python tuple/Iterable coefficient input is represented by Reaper lists.
- Python exception classes and exact diagnostics are not yet mapped one-to-one.
- Reaper's numeric kind does not distinguish integer-valued floats from integers.
- The canonical K3 parser remains in the sibling arithmetic module; the caller must select the PAD/RAW grammar explicitly rather than auto-detect it.
- The Reaper fixture is added to the reference-runtime CI workflow but has not yet been observed executing.

Retain the Python syntax module until differential tests cover the complete canonical/PAD/RAW grammar matrix, coefficient types and overflow/resource boundaries, and Kaskad's public package callers explicitly route through the appropriate Reaper dialect.
