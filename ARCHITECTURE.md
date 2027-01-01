# Kaskad — System Core

**Kaskad** is a formal mathematical research and computation environment for the K3 positional system. **Kaskad Workbench** is the primary desktop surface; canonical mathematics and evidence live in versioned research records, not in the UI or website.

## One research graph

```text
Foundations → Definitions → Claims → Proof Obligations
            → Proofs / Counterexamples
            → Reproducible finite computation → Publication
```

## Compact domain model

| Core record or service | Single responsibility |
|---|---|
| **Foundation Book** | Canonical notation, assumptions, definitions and dependency order. |
| **Claim Ledger** | Stable IDs, exact statements, prerequisites and epistemic state. |
| **Proof Desk** | Human-readable derivations and machine-checkable proof artifacts. |
| **Finite Lab** | Exact finite enumeration, arithmetic and experiments. |
| **Counterexample Atlas** | Minimal counterexamples and explicit claim boundaries. |
| **Review Frontier** | Open obligations, independent review and unresolved steps. |
| **Publication Press** | Reader-facing documents projected from reviewed source records. |
| **Workbench / CLI / site** | Different views of the same canonical records, not separate sources of truth. |

## Evidence and computation

Every claim has exactly one visible status: definition, conjecture, proved, refuted, conditional, computationally verified within a stated finite domain, or open. Finite enumeration does not prove a general theorem; passing tests verifies program behavior, not a mathematical proposition. Proof records cite their definitions and dependencies. Computation receipts retain algorithm version, domain bounds, arithmetic model, seed where applicable, command and output hash. Failed approaches and negative results remain traceable evidence.

Keep the reference implementation exact and small. Integer/rational exactness must be distinguished from floating-point exploration. Native accelerators are cross-checked against deterministic reference vectors. Every result states its method and limits.

## Product and ownership

Workbench combines K3 calculation, notation inspection, claim/proof review, finite experiments, counterexamples and publication. Services manage claims, proofs and computation; adapters provide desktop, CLI, site, documents and conformance checks. **Kaskad owns K3 definitions, claim semantics, proof records, exact finite algorithms and publications.** Reaper may provide executable research tooling; Ynifed may reference decisions/reviews, but neither replaces Kaskad's mathematical authority. No generic productivity or monitoring layer belongs in the mathematical core.

## Native desktop Workbench

`src/kaskad_k3/workbench_studio.py` is the primary native desktop projection of the research system. Its Arithmetic surface calls the canonical exact K3 API; Research Ledger persists user-authored working hypotheses and evidence in a separate hash-chained local store; Claim Registry reads `docs/K3_CLAIM_REGISTRY.json` and `review_frontier.py` without mutating claims.

- Registry statements and evidence statuses are read-only and remain owned by the repository's canonical JSON record.
- Claim dependencies are checked through the existing review-frontier service; the resulting queue is review planning only.
- Source documents are opened from the selected checkout after canonical path resolution; the viewer is read-only and has no network fallback.
- A packaged application without a local checkout can connect to a repository folder chosen by the user.
- The desktop interface never promotes a claim, edits a proof, or treats a computation receipt as proof.

## Verification and invariants

Run the repository's package, corpus and claim-graph validators alongside tests. Arithmetic requires exact boundary and round-trip fixtures; claims require dependency/status records; computation requires reproducible bounds; publications must trace to reviewed sources.

- Definitions have one canonical source.
- Claims never lose epistemic status or proof dependencies.
- Computational bounds and numeric model are explicit.
- Open questions remain open until proof obligations are met.


## Unified research-monolith realization contract

Kaskad is one authoritative mathematical research corpus and one coherent Workbench experience. Its monolith is the canonical research graph—foundations, definitions, claims, proofs, counterexamples, finite-computation evidence and publication—not a mandate to turn scientific material into one executable or one mutable database.

- Keep each mathematical statement, proof, source citation, epistemic status and evidence record canonical exactly once. Workbench, CLI, search and publication surfaces are projections over those records.
- Preserve domain boundaries between mathematical source material, proof/evidence review, exact finite computation and presentation. A finite computation never silently promotes a conjecture to a theorem.
- Optional Reaper/Pytyliki support remains an adapter layer with versioned contracts; it must not own or rewrite axioms, proofs, theorem statements, notation or claim status.
- Compose native support through the existing root CMake graph. The supported calculators and search/workbench modules share canonical records and exact reference vectors rather than maintaining independent research state.
- Consolidate source records or tools only after identifier/link/provenance checks, exact-arithmetic fixtures, proof-review checks and generated-publication parity pass.

A unification change is complete only when every reader-facing surface resolves to the same versioned research source and every computational result retains its bounded domain, precision and evidence status.


## Implementation map and verification evidence

**Document status:** mathematical research and computation architecture. Software tests verify implementation behavior over their exercised inputs; they do not, by themselves, prove unrestricted mathematical claims.

| Concern | Implementation | Test or validation source |
|---|---|---|
| Native K3 representation and operations | [native/k3/include/kaskad/k3.h](native/k3/include/kaskad/k3.h), [native/k3/src/k3.c](native/k3/src/k3.c) | [native/k3/tests/test_k3.c](native/k3/tests/test_k3.c) |
| Predicate graph support | [native/predicates](native/predicates/) | [native/predicates/tests/test_predicate_graph.c](native/predicates/tests/test_predicate_graph.c) |
| Native research/workbench services | [native/research_workbench](native/research_workbench/), [native/research_search](native/research_search/) | [native/research_workbench/tests/test_catalog.c](native/research_workbench/tests/test_catalog.c), [native/research_search/tests/test_search.c](native/research_search/tests/test_search.c) |
| Python package and test entry | [pyproject.toml](pyproject.toml) | [README.md](README.md) documents the Python test entry; native targets are defined by [CMakeLists.txt](CMakeLists.txt). |

The source and test paths were confirmed in the repository tree on 2026-12-30. The editorial pass did not run pytest or native tests. Each result must retain its algorithm version, input domain, precision and finite bounds; do not describe a passing implementation test as a proof of a theorem.

## Claim-state model and proof obligations

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Definition: notation and assumptions fixed
    Draft --> Conjecture: testable mathematical claim stated
    Conjecture --> Open: proof obligation recorded
    Open --> Proved: complete proof reviewed
    Open --> Refuted: counterexample established
    Open --> Conditional: additional assumptions required
    Open --> ComputedFinite: bounded domain exhaustively checked
    ComputedFinite --> Open: general proof still required
    Proved --> [*]
    Refuted --> [*]
    Conditional --> [*]
```

A finite-computation result must state the exact domain and cannot automatically advance to the proved state. A conjecture is not a theorem because it agrees with selected examples; a numerical approximation is not an exact result; a counterexample refutes only the claim whose assumptions it satisfies.

## Mathematical and computational edge cases

- Define the radix, coefficient domain, index direction, normalization and treatment of leading or trailing zero groups before using positional notation.
- Keep the separator **k** distinct from multiplication; for K3 the positional base is (B = 1000 = 10^3).
- State whether operations are exact integer operations, rational operations, floating-point approximations or finite enumerations.
- Document overflow/underflow, precision loss, non-normalized values, empty sequences, negative inputs and invalid domains wherever the specific operation admits them.
- Preserve counterexamples and unresolved proof obligations; do not delete them during consolidation simply because a newer document uses different terminology.

When a formula, claim or proof changes, update its canonical research record, dependent references and relevant exact-arithmetic fixtures together. The Workbench and publication surfaces must remain projections of the reviewed mathematical source.
