# HYR determinism and scheduling invariants v1

**Role:** mathematical and reproducibility analysis for HopeYouRise runtime  
**Status:** proof obligations and testable hypotheses, not a claim of a completed formal proof.

## State and identity model

An entity identity is the tuple (world ID, slot index, generation). Reuse is legal only after destruction advances the generation; generation exhaustion retires the slot. A component archetype is identified by a stable component bit mask. Column layout depends on the registered component descriptors and their validated size/alignment.

## Chunk invariants

For each active chunk:
1. The archetype index names one immutable component signature.
2. (0 \le count \le capacity \le 64).
3. Each row in ([0,count)) has exactly one live entity handle.
4. The entity slot maps back to that chunk and row.
5. Every component column lies within the chunk storage range and satisfies its declared alignment.
6. Removing a row may move the last row; the moved entity's slot must be updated atomically.

Archetype migration preserves the byte representation of components in the intersection of the old/new signatures and zero-initializes newly added components.

## Query invariants

A query captures world ID and revision. Any mutation increments the revision; a query with a different captured revision is rejected rather than silently observing a mixed world. Stable traversal order is archetype index, chunk index, row index. This is deterministic iteration, not a cross-platform floating-point determinism guarantee.

## Scheduler proof obligations

For each batch, system dependencies must be satisfied and write sets must not intersect another concurrent job's read/write sets. Completion order is not simulation order: outputs are folded in stable system-ID order at a barrier. Cancellation and failure must have defined commit/rollback behavior.

## Reproducibility plan

- property-based tests for create/destroy/migrate/query sequences;
- independent recomputation of chunk occupancy and entity-slot back-references;
- randomized scheduler completion-order test with identical final state digest;
- benchmark with a fixed seed, hardware/software metadata and baseline revision;
- archive raw samples and scripts; report confidence intervals instead of a single “speedup” figure.

A passing fixture is evidence for the exercised cases only. Mathematical proof claims require a formal model, assumptions and independent review.
