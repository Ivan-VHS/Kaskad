# Minkowski Factory v2 — implementation and integration record

**Repository:** Ivan-VHS/Kaskad  
**Branch:** feat/minkowski-factory-cascade-v2  
**Parent model:** docs/07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md  
**Extension:** docs/07-applied-models/MINKOWSKI_FACTORY_COMPLETION_V2.md  
**Date:** 2026-12-31

## Known / inferred / unknown

- **Known:** Kaskad v1 already defines the applied Minkowski spacetime model and preserves K3 axioms.
- **Known:** Reaper exposes the baseline `minkowski_interval(ct, spatial)` with signature (+---).
- **Known:** Kaskad's current Python package and test tree are the existing reference implementation and validation surface.
- **Inferred:** A bounded exact-rational metric-family analyzer is a suitable applied extension inside `kaskad_k3`.
- **Unknown:** Whether the family-completion model yields a research result beyond a well-defined exact computational framework and known matrix theory.
- **Unknown:** Runtime compatibility of the new Reaper fixture until run by the repository's Reaper workflow/host.

## Implementation stages

| # | Stage | Acceptance evidence | Status |
|---:|---|---|---|
| 1 | Inspect existing Kaskad v1, package, test, computation-plan and Reaper metric contracts. | Source paths and ownership documented. | Complete |
| 2 | Preserve K3 axioms and Reaper ownership; define exact rational API. | v2 spec and API boundaries. | Complete |
| 3 | Implement affine quadratic family extrema and sign spectra. | Exact rational reference code and unit tests. | Complete |
| 4 | Implement concrete inertia and diagonal-family signature spectrum. | Exact congruence elimination and bounded-state dynamic program. | Complete |
| 5 | Add typed request schema and export API through `kaskad_k3`. | Schema and package exports. | Complete |
| 6 | Connect docs and implementation traceability. | Applied-model index, docs index, root READMEs and traceability map. | Complete |
| 7 | Add Reaper baseline conformance fixture. | Reaper source fixture; host execution remains CI/host gated. | Added; host not yet run |
| 8 | Run focused Python tests. | Deterministic test output attached to PR. | Complete locally |
| 9 | Verify repository CI and read-after-write sources. | CI status and exact commit inspection. | Pending CI |
| 10 | Independent review and research novelty comparison. | Reviewed proof notes and comparison with established literature. | Open |

## Proof and implementation boundary

The exact range formula and connected-box no-gap lemma are proved in the v2 mathematical document. Tests check the implementation on a bounded suite; they do not prove the mathematical statement for all dimensions. The diagonal signature-spectrum dynamic program is a finite algorithm over independently varying diagonal entries. The general non-diagonal family signature problem is not implemented.

## Reproduction

```bash
python -m unittest discover -s tests -p 'test_minkowski_factory.py' -v
```

The Reaper fixture is `tests/reaper/minkowski_factory_baseline.rpr`; it must be executed by the existing Reaper test runner before marking that host integration as verified.
