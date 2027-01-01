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


## Bounded event queue invariants

The native HopeYouRise C17 event queue is a bounded transport, not a policy dispatcher. Its current contract uses a 256-record queue and at most 32 inline payload bytes per record.

- Accepted publications have nondecreasing ticks and bus-assigned, strictly increasing sequence IDs.
- A drain-through-tick returns records in publication order and consumes none of them when the caller's output buffer is too small.
- Peek/drain output regions must not overlap the bus object or each other; a rejected alias leaves the queue unchanged.
- Clearing pending records preserves the sequence counter and tick watermarks. A new independent timeline requires a newly initialized bus.
- The Reaper event-policy layer may sort by priority, but priority is not part of the native C17 `HyrEvent` record.

The native regression suite must remain the executable authority for these cases. This property note is a cross-review invariant, not a substitute for CTest or Zig build evidence.
