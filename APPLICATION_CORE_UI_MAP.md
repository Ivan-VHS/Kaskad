# Kaskad — Application Core & UI Reachability Map

## Product boundary

**One product:** Kaskad K3 Research Workbench.  
**Canonical data:** versioned definitions, claims, proofs, counterexamples and evidence records.  
**Domain core:** Swift 6 K3Swift plus C11 K3Core in `native-k3`.  
**UI status:** no desktop application target is present in the inspected Swift package; the Workbench shell remains to be built.

## Application kernel

The Workbench kernel must own workspace lifecycle, canonical-record loading, stable-ID lookup, dependency graph construction, command dispatch, exact-computation jobs, provenance tracking and deterministic publication/export receipts. Views are projections of canonical records and must never silently rewrite mathematics.

## Module-to-UI map

| Module | Main UI destination | Required reachable actions |
|---|---|---|
| Foundation Book | Foundations | Browse axioms, assumptions, notation and definitions |
| Claim Ledger | Claims | Search claims, inspect status, dependencies and revision history |
| Proof Desk | Proofs | View derivations, obligations and machine-checkable artifacts |
| Finite Lab | Computation | Run bounded exact computations and inspect receipts |
| Counterexample Atlas | Counterexamples | Compare minimal counterexamples and explicit scope limits |
| Review Frontier | Review | Browse open obligations and independent-review state |
| Evidence Receipt | Evidence | Inspect algorithm, domain, arithmetic model and output hash |
| Publication Press | Publish | Preview and export handbook/site/print projections |

## Native rules

Create a SwiftUI macOS application target that consumes the existing K3Swift package; keep all mathematical/domain logic in K3Core/K3Swift. No web runtime UI. Keep the core library portable and the native shell thin.

A finite computation never silently promotes a conjecture or open claim to a theorem. Exact arithmetic, approximation and finite-domain computation remain visibly distinct. Epistemic status and provenance must be present in each relevant detail view.

## Completion gate

First qualify the existing K3Core/K3Swift public API, then add the SwiftUI app target and typed view models. Require view-model tests over known K3Word vectors, read-only projection tests, offline operation, deterministic export and a clean `swift test`/app build.