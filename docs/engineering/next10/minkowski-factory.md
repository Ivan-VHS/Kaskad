# Minkowski Factory — NEXT-10 implementation forecast

**Task:** Formalize and register the Minkowski Factory applied mathematical model in Kaskad.  
**Owner repository:** Ivan-VHS/Kaskad  
**Target:** documentation-only applied model; no change to the K3 axioms, canonical syntax, or claim registry.  
**Base revision:** task-start HEAD was not captured before the first write; this is recorded as an evidence gap rather than reconstructed after the fact. The initial task forecast was committed as 1f0ad8e1413aeb5f840e72b5f1c7ea9a01bb5ebe.  
**Date:** 2026-12-31

## Known / Inferred / Unknown

- **Known:** Reaper already exposes the Minkowski quadratic interval with signature (+---); Kaskad is mathematics-first and allows applied models provided they retain their own types, units, assumptions and evidence boundaries.
- **Known:** K3 uses radix 1000 and the letter k as a lexical separator. Neither is a spacetime metric or a physical unit.
- **Inferred:** A factory interpretation can be made coherent as a typed event/process/causal-flow model over flat Minkowski spacetime.
- **Unknown:** Whether the proposed model yields any scientifically novel result beyond a new applied vocabulary and a structured use of established special relativity. No novelty claim is made.
- **Unknown:** Whether a future K3 fixed-resolution coordinate encoding will be useful in a concrete experiment or workflow.

## Ten stages

| # | Stage / outcome | Dependency | Acceptance gate / evidence | Risk / contingency | Confidence | Final observed state |
|---:|---|---|---|---|---|---|
| 1 | Inspect Kaskad scope, current K3 boundaries, applied-model conventions and Reaper's existing Minkowski primitive. | None | Sources and ownership boundaries identified. | Avoid treating a Reaper helper as a Kaskad implementation. | High | Verified — source, ownership and existing Reaper primitive inspected |
| 2 | Freeze the model contract: flat spacetime, signature (+---), units, event/process/resource types, and non-goals. | 1 | A self-contained scope and notation section exists. | Do not silently generalize to curved spacetime. | High | Verified — scope and notation published |
| 3 | Derive the invariant-interval and Lorentz-boost identities used by the model. | 2 | Algebraic derivation is explicit and dimensionally consistent. | Use a narrower 1+1D boost example if the derivation grows ambiguous. | High | Verified — boost identity derived and exact example recomputed |
| 4 | Define factory semantics: event stations, world-lines, causal transport, process ordering, proper-time clocks and resource records. | 2–3 | Every metaphor maps to a defined object and has a stated limit. | Mark all non-standard terminology as local model vocabulary. | High | Verified — factory object map and causal ordering specified |
| 5 | Formalize four-momentum, the stress-energy tensor and conservation assumptions. | 2–4 | Isolated-system and source-term cases are separated; units and index conventions are stated. | Do not invent engineering laws from tensor notation. | High | Verified — four-momentum and stress-energy assumptions specified |
| 6 | Define the optional K3 bridge as fixed-resolution, signed integer encoding with explicit quantization error. | 2–5 | Encoding preserves units/resolution metadata and cannot replace real coordinates. | Keep the bridge optional; no change to K3 positional axioms. | Medium | Verified — K3 quantization bridge and error bound specified |
| 7 | Add exact worked examples and edge cases: timelike, null, spacelike, and a Lorentz boost. | 3–6 | Independent arithmetic recomputation agrees with all displayed values. | Any approximate conversion is labeled and reproducible. | High | Verified — exact examples recomputed |
| 8 | Publish the complete applied-model document and add it to the relevant Kaskad indexes. | 2–7 | All relative links resolve; document labels status and limitations. | No status promotion without proof/review. | High | Verified — model published and all four indexes updated |
| 9 | Validate the resulting repository artifact and cross-links; report the checks actually performed. | 8 | Read-after-write fetch confirms content and index entries; no unsupported test claim. | If no local checkout is available, state that unit/CI tests were not run. | High | Partial — GitHub read-after-write verified; CI snapshot has one unrelated UI-layout job failure and other jobs pending/in progress |
| 10 | Reforecast remaining work: independent review, deeper model validation, and any justified reference-data/schema follow-up. | 9 | Next steps are evidence-gated and distinguish required from optional work. | Do not add runtime dependencies or code without a real consumer. | Medium | Predicted — not executed; independent review and a concrete empirical use case remain open |

## Completion evidence — 2026-12-31

- Main theory: [docs/07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md](../../07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md), 514 lines; read-after-write blob SHA: 8e7b37ca5b9f85a9c7effe09f94dda08b177c1e3. Creation commit: 989f1c3ca0a4334039201c66a73a2a35fbea6525.
- Navigation updated: docs/README.md, docs/07-applied-models/README.md, docs/INDEX.md, root README.md and README.ru.md. Their read-after-write fetches confirm the new link.
- Exact examples independently recomputed: intervals 64 m², 0 m² and -144 m²; boost β=3/5 gives (ct',x')=(8 m,0 m) and preserves 64 m²; proper time is approximately 26.6851276 ns.
- The coordinate-quantization error bound was algebraically checked and evaluated for a 1 cm example; it is an upper bound, not a measurement.
- GitHub check snapshot for content commit 7dea05c930b886fad547152bd952d43ea29062db: the “UI Layout Contract” job failed in tests/test_ui_layout_16x9_8k.py. Its workflow targets 8K/16:9 display-profile, CSS and UI entrypoint files, not the new mathematical document. The exact failed assertion/log text was not available through the connected GitHub read interface, so root cause is **unconfirmed**. Other reported jobs were queued or in progress at the time of inspection.
- No local checkout, documentation linter, or full test suite was executed in this session. No code/runtime implementation of a factory simulator is claimed.

## Non-negotiable invariants

1. The Minkowski metric signature is fixed as (+---) throughout this edition.
2. A sign change in a quadratic interval changes the causal class under a chosen convention; it is not a cosmetic rename.
3. The factory is an applied interpretation, not a replacement for special relativity or a claim that a literal factory exists in spacetime.
4. K3 remains a separate positional system. The model may encode sampled coordinates but may not redefine B=1000, k, or the K3 canonical form.
5. Definitions, classical identities, derived lemmas, numerical illustrations, hypotheses and implementation status remain distinct.
