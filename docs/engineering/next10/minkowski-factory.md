# Minkowski Factory — NEXT-10 implementation forecast

**Task:** Formalize and register the Minkowski Factory applied mathematical model in Kaskad.  
**Owner repository:** Ivan-VHS/Kaskad  
**Target:** documentation-only applied model; no change to the K3 axioms, canonical syntax, or claim registry.  
**Base revision:** inspected main at task start; exact commit SHA is not yet pinned in this forecast.  
**Date:** 2026-12-31

## Known / Inferred / Unknown

- **Known:** Reaper already exposes the Minkowski quadratic interval with signature (+---); Kaskad is mathematics-first and allows applied models provided they retain their own types, units, assumptions and evidence boundaries.
- **Known:** K3 uses radix 1000 and the letter k as a lexical separator. Neither is a spacetime metric or a physical unit.
- **Inferred:** A factory interpretation can be made coherent as a typed event/process/causal-flow model over flat Minkowski spacetime.
- **Unknown:** Whether the proposed model yields any scientifically novel result beyond a new applied vocabulary and a structured use of established special relativity. No novelty claim is made.
- **Unknown:** Whether a future K3 fixed-resolution coordinate encoding will be useful in a concrete experiment or workflow.

## Ten stages

| # | Stage / outcome | Dependency | Acceptance gate / evidence | Risk / contingency | Confidence | Initial state |
|---:|---|---|---|---|---|---|
| 1 | Inspect Kaskad scope, current K3 boundaries, applied-model conventions and Reaper's existing Minkowski primitive. | None | Sources and ownership boundaries identified. | Avoid treating a Reaper helper as a Kaskad implementation. | High | Verified by source inspection |
| 2 | Freeze the model contract: flat spacetime, signature (+---), units, event/process/resource types, and non-goals. | 1 | A self-contained scope and notation section exists. | Do not silently generalize to curved spacetime. | High | Ready |
| 3 | Derive the invariant-interval and Lorentz-boost identities used by the model. | 2 | Algebraic derivation is explicit and dimensionally consistent. | Use a narrower 1+1D boost example if the derivation grows ambiguous. | High | Ready |
| 4 | Define factory semantics: event stations, world-lines, causal transport, process ordering, proper-time clocks and resource records. | 2–3 | Every metaphor maps to a defined object and has a stated limit. | Mark all non-standard terminology as local model vocabulary. | High | Ready |
| 5 | Formalize four-momentum, the stress-energy tensor and conservation assumptions. | 2–4 | Isolated-system and source-term cases are separated; units and index conventions are stated. | Do not invent engineering laws from tensor notation. | High | Ready |
| 6 | Define the optional K3 bridge as fixed-resolution, signed integer encoding with explicit quantization error. | 2–5 | Encoding preserves units/resolution metadata and cannot replace real coordinates. | Keep the bridge optional; no change to K3 positional axioms. | Medium | Ready |
| 7 | Add exact worked examples and edge cases: timelike, null, spacelike, and a Lorentz boost. | 3–6 | Independent arithmetic recomputation agrees with all displayed values. | Any approximate conversion is labeled and reproducible. | High | Ready |
| 8 | Publish the complete applied-model document and add it to the relevant Kaskad indexes. | 2–7 | All relative links resolve; document labels status and limitations. | No status promotion without proof/review. | High | Ready |
| 9 | Validate the resulting repository artifact and cross-links; report the checks actually performed. | 8 | Read-after-write fetch confirms content and index entries; no unsupported test claim. | If no local checkout is available, state that unit/CI tests were not run. | High | Ready |
| 10 | Reforecast remaining work: independent review, deeper model validation, and any justified reference-data/schema follow-up. | 9 | Next steps are evidence-gated and distinguish required from optional work. | Do not add runtime dependencies or code without a real consumer. | Medium | Predicted |

## Non-negotiable invariants

1. The Minkowski metric signature is fixed as (+---) throughout this edition.
2. A sign change in a quadratic interval changes the causal class under a chosen convention; it is not a cosmetic rename.
3. The factory is an applied interpretation, not a replacement for special relativity or a claim that a literal factory exists in spacetime.
4. K3 remains a separate positional system. The model may encode sampled coordinates but may not redefine B=1000, k, or the K3 canonical form.
5. Definitions, classical identities, derived lemmas, numerical illustrations, hypotheses and implementation status remain distinct.
