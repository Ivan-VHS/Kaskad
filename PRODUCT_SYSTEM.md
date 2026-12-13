# Kaskad — Complete Product System

## Product boundary

**Kaskad** is a formal mathematical research and computation environment for the K3 positional system. Its primary application is **Kaskad Workbench**, with the existing desktop entry point at `desktop/kaskad_desktop.py`. The system connects definitions, claims, proof obligations, exact finite computation, counterexamples and publication without confusing one kind of evidence for another.

## Canonical application stack

```text
Kaskad Workbench — research home, calculator, evidence and publication
  ├─ K3 Calculator
  ├─ Foundation Book and notation browser
  ├─ Claim Ledger / Proof Desk
  ├─ Finite Lab and Counterexample Atlas
  └─ Publication Press
Application services — project, claim, proof, computation and export workflows
Mathematical frameworks — canonical K3 values, exact arithmetic and invariants
Research modules — definitions, claims, proof obligations and finite experiments
Persistence — versioned records, source references and computation receipts
Platform adapters — desktop UI, CLI, document and test integrations
Helper tools — corpus validator, finite enumerator, proof receipt checker
```

## Main application and helper tools

- **Kaskad Workbench** is the single user-facing research centre.
- **K3 Calculator** performs exact operations and exposes the representation of values.
- **Foundation Book** browses canonical notation, assumptions and dependency order.
- **Claim Ledger** tracks stable claim IDs and epistemic status.
- **Proof Desk** presents derivations and machine-checkable proof artifacts.
- **Finite Lab** runs bounded exact enumeration with explicit domain limits.
- **Counterexample Atlas** stores minimal counterexamples and claim boundaries.
- **Publication Press** renders reviewed material from canonical sources.
- CLI tools remain small deterministic clients of the same mathematical core.

## Evidence discipline

A claim is explicitly one of: definition, conjecture, proved, refuted, conditional, computationally verified within a stated finite domain, or open. A finite sweep cannot promote a conjecture to theorem. Passing tests verifies software behavior on those tests, not a general mathematical proposition. Every proof records its dependencies; every computation records algorithm version, bounds, arithmetic model, seed where applicable, command and output hash.

## Visual and interaction system

Use the repository's `design-system/` tokens and Ivan-VHS black / white / yellow identity. Keep mathematical notation, exact values and evidence status visually distinct. Never use brand color to imply proof status. Provide copyable canonical values, accessible tables, high-DPI layouts, keyboard navigation and clear domain-bound warnings.

## Frameworks and ownership

The exact arithmetic core owns parsing, canonical formatting, arithmetic, comparison and valuation. The claim framework owns claim identity and status transitions. The proof framework owns dependencies and derivation records. The computation framework runs bounded experiments in isolation. The publication layer renders reviewed artifacts without silently changing their mathematical source.

Reaper may provide language tooling, and Ynifed may keep references to decisions, but Kaskad owns mathematical definitions and proof status. No generic productivity feature belongs in the mathematical core.

## Completion gates

Every arithmetic operation needs exact boundary tests and canonical round-trip tests. Every claim needs a status and dependency record. Every computational result needs reproducible bounds and a receipt. Every publication must trace back to reviewed sources. Keep theorem truth, finite verification and software test results explicitly separate.
