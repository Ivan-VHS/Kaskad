# HYR render graph arithmetic and invariants v1

Kaskad owns independent arithmetic review and reproducible reference vectors; the native implementation remains in HopeYouRise.

## Surface memory estimate

For a tightly packed image resource:

`bytes = width × height × bytes_per_pixel × samples`

The RGBA16F format uses 8 bytes per pixel. The reference vectors include 1920×1080 RGBA16F at 1× and 4× MSAA, 1280×720 RGBA8, and 3840×2160 RGBA16F. A backend must add native row/heap alignment, tiled layout, compression metadata and allocator overhead; these values are only a logical lower bound.

## Lifetime aliasing

Each resource lifetime is an inclusive interval `[first_order,last_order]`. Slot reuse is safe only when one interval ends strictly before the other begins:

`A.last_order < B.first_order OR B.last_order < A.first_order`

Equality is overlap, not reuse. Format, extent and sample count must also match under the current HYR planner policy.

## Dependency invariants

A read must be preceded by an initialized imported resource or a dominating writer. Write-after-read and write-after-write edges must appear in the DAG. A cycle is rejected. A stable Kahn selection order ensures identical input graph descriptors produce an identical pass order.

Reference vectors are machine-readable at `config/examples/hyr-render-graph-reference-vectors.v1.json`. They are arithmetic expectations, not results from a theorem prover or hardware profiler.
