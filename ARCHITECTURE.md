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

## Verification and invariants

Run the repository's package, corpus and claim-graph validators alongside tests. Arithmetic requires exact boundary and round-trip fixtures; claims require dependency/status records; computation requires reproducible bounds; publications must trace to reviewed sources.

- Definitions have one canonical source.
- Every claim has a visible epistemic status.
- Computational bounds are always disclosed.
- Proof dependencies are traceable and reviewable.
- Open questions remain open until the required proof obligation is met.


## Ivan-VHS portfolio architecture

This repository follows the [Ivan-VHS System Architecture v1](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md). Its local layer and ownership map is recorded in [docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md](docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md), with the machine-readable profile at [.vhs/repository-architecture.v1.json](.vhs/repository-architecture.v1.json). These are architecture and path maps, not claims that every planned capability is already implemented.
