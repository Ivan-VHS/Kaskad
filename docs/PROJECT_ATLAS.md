# Project Atlas — Kaskad

> A research-to-proof-to-publication map for the K3 positional system.

**Mission.** Mathematical research repository for the K3 positional system, connecting exact computation, formal claims, proof obligations, counterexamples, reproducible experiments and explanatory publications.

## Start here

[README](README.md) · [Architecture](ARCHITECTURE.md) · [Research Workbench](control-center/index.html) · [Control Center catalogue](control-center/catalog.json) · [CI](https://github.com/Ivan-VHS/Kaskad/actions)

## Research evidence spine

The flow keeps mathematical objects, claims, proof status, finite computations and publication distinct. A computational result can support a claim, but it does not automatically establish a general theorem.

```mermaid
flowchart LR
    N0["Research Workbench"]
    N1["Exact K3 core"]
    N2["Claim ledger"]
    N3["Proof frontier"]
    N4["Validators and counterexamples"]
    N5["Computation evidence"]
    N6["Book and publication surface"]
    N0 --> N1
    N1 --> N2
    N2 --> N3
    N3 --> N4
    N4 --> N5
    N5 --> N6
```

| Stage | Source | Responsibility |
|---|---|---|
| Research Workbench | [`desktop/kaskad_desktop.py`](desktop/kaskad_desktop.py) | Research workspace for questions, computations, claims and publication tasks. |
| Exact K3 core | [`src/kaskad_k3/core.py`](src/kaskad_k3/core.py) | Canonical positional representation and exact arithmetic. |
| Claim ledger | [`src/kaskad_k3/research_ledger.py`](src/kaskad_k3/research_ledger.py) | Versioned claims with explicit proof and evidence states. |
| Proof frontier | [`src/kaskad_k3/proof_frontier.py`](src/kaskad_k3/proof_frontier.py) | Open proof obligations and dependencies that remain unresolved. |
| Validators and counterexamples | [`scripts/validate_k3_claim_graph.py`](scripts/validate_k3_claim_graph.py) | Check claim-graph consistency and the associated mathematical contracts. |
| Computation evidence | [`src/kaskad_k3`](src/kaskad_k3) | Bounded experiment records, reproducible inputs and verification receipts. |
| Book and publication surface | [`book · site`](book) | Publish definitions and results with traceability back to claims and evidence. |

## Claim and evidence rules

- **Definitions first:** every theorem-like statement must refer to versioned definitions and notation.
- **Claim states stay explicit:** proved, refuted, conjecture, conditional and open are different states.
- **Proof obligations are first-class:** unresolved assumptions and dependencies remain visible in the frontier.
- **Experiments are bounded:** record the arithmetic model, bounds, algorithm, input, seed and verifier version.
- **Counterexamples are reproducible:** keep minimal inputs and the exact definition version they challenge.
- **Publication is downstream:** book and site output should link back to claims, sources and computation receipts.

## Component constellation

The [Control Center catalogue](control-center/catalog.json) is the authoritative inventory for the Workbench, exact K3 core, research ledger, proof frontier, finite experiment lab, counterexample atlas, receipt layer, publication press, validators, schemas and Reaper binding. Its maturity labels remain the source of truth.

## Verification route

- [Control Center catalogue validator](control-center/validate.py)
- [K3 claim-graph validator](scripts/validate_k3_claim_graph.py)
- [Foundation validator](scripts/validate-foundation.mjs)
- [Framework mathematics validator](scripts/validate-framework-mathematics.mjs)
- [Book edition validator](scripts/validate-book-edition.mjs)
- [CI and recorded results](https://github.com/Ivan-VHS/Kaskad/actions)

The Atlas is a navigation and traceability layer. It does not label an open proof obligation as solved merely because a finite experiment passes.

---
*Atlas schema: v1 · Repository: `Ivan-VHS/Kaskad` · Updated: 2026-12-27*
