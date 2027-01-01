# HYR runtime v2 determinism properties

**Task:** `2027-01-01-hyr-reaper-runtime-expansion-v2`  
**Owner:** Kaskad — exact arithmetic and reproducible invariants.

## Spatial grid

For signed integer coordinate (x) and positive cell width (s), the cell coordinate is floor division:

[
c(x,s)=leftlfloorrac{x}{s}ightfloor
]

This is not truncation toward zero. For example, a coordinate just below zero belongs to cell (-1), not cell (0). The RPR grid mapping is required to preserve this rule.

## Stable AABB pair order

Given a slot-sorted bounds list, emit candidate pairs in lexicographic order by ((slot_a, slot_b)), with (slot_a < slot_b). Bounds are half-open, so touching edges do not overlap. Pair buffers are bounded and overflow must be reported, not silently truncated.

## Animation rational-rate invariant

An animation state stores rate numerator (n), denominator (d>0), frame index (f) and remainder (r). Per simulation tick:

[
a=r+n,quad Delta f=lfloor a/dfloor,quad r'=amod d
]

The remainder remains in ([0,d)). This prevents floating-point drift for rates such as 1/2 or 3/2.

## Rollback sequence invariant

Input sequence is strictly increasing per player. Tick order across the batch is non-decreasing. A record at or before the confirmed tick is a conflict; a late unconfirmed record inside the rollback window is eligible for resimulation; older input is rejected.

## Asset graph

Every dependency references a catalogued asset, IDs and paths are unique, and a cook order exists iff the dependency graph is acyclic. Stable source order breaks topological ties. A package cannot omit a dependency of a selected asset.

## Evidence scope

Finite boundary fixtures validate these definitions. They do not prove all possible 32-bit states or certify cross-platform runtime determinism without native differential runs.
