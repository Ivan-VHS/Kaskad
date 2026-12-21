# Kaskad — K3 Proof Atlas Architecture

## Product identity

**Kaskad is a formal mathematical research environment for the K3 positional system.** Its purpose is to keep definitions, claims, proof obligations, exact finite computation and publications connected without confusing one kind of evidence for another.

The new organizing idea is **K3 Proof Atlas**:

`Foundations → Definitions → Claims → Proof Obligations → Proofs / Counterexamples → Reproducible Computation → Publication`

## Domain vocabulary

| Canonical name | Responsibility |
|---|---|
| **Foundation Book** | Canonical notation, assumptions, definitions and dependency order. |
| **Claim Ledger** | Stable claim IDs, exact statements, prerequisites and epistemic status. |
| **Proof Desk** | Human-readable derivations and machine-checkable proof artifacts. |
| **Finite Lab** | Exact finite enumeration, arithmetic and computational experiments. |
| **Counterexample Atlas** | Minimal counterexamples and explicit boundaries of claims. |
| **Review Frontier** | Open obligations, independent review and unresolved steps. |
| **Publication Press** | Reader-facing documents generated from reviewed source material. |

## Evidence discipline

Every claim has one explicit state: **definition, conjecture, proved, refuted, conditional, computationally verified within a stated finite domain, or open**. A finite sweep cannot promote a conjecture to theorem. A program passing tests verifies the program's behavior on those tests, not the truth of a general mathematical proposition.

A proof record cites the exact definitions and earlier claims it uses. A computational record contains the algorithm version, domain bounds, arithmetic model, input seed if applicable, output hash and reproduction command. Negative results and failed approaches are preserved as useful evidence rather than silently overwritten.

## Ownership boundaries

- Kaskad owns K3 mathematics, claim semantics, proof records, exact finite algorithms and publications.
- Reaper may be used for executable research scripts or a formal source profile, but Kaskad remains authoritative for mathematical definitions and claim status.
- Ynifed may archive a reference to a decision or review event; it does not own theorem semantics.
- No generic analytics, productivity or system-monitoring features belong in the mathematical core.

## Runtime design

Keep the reference implementation exact and small. Distinguish integer/rational exactness from floating-point exploratory tools in APIs and output labels. Native accelerators must be cross-checked against the reference implementation on deterministic vectors. A result stores both the method and the domain limits, so a future implementation cannot quietly change the meaning of an experiment.

The research site, desktop workbench and CLI are projections of the same canonical records. They must not maintain independent copies of definitions or claim status.

## First vertical slice

1. Select one foundational definition and assign stable identifiers.
2. Express one claim with explicit dependencies and proof obligations.
3. Add an exact finite experiment plus at least one boundary/counterexample fixture.
4. Render the same claim record in CLI, workbench and publication output.
5. Add a validation that prevents computational evidence from being labelled as a proof.

## Invariants

- Definitions have one canonical source.
- Every claim has a visible epistemic status.
- Computational bounds are always disclosed.
- Proof dependencies are traceable and reviewable.
- Open questions remain open until the required proof obligation is met.


## Ivan-VHS portfolio architecture

This repository follows the [Ivan-VHS System Architecture v1](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md). Its local layer and ownership map is recorded in [docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md](docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md), with the machine-readable profile at [.vhs/repository-architecture.v1.json](.vhs/repository-architecture.v1.json). These are architecture and path maps, not claims that every planned capability is already implemented.
