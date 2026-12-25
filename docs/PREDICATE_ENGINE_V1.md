# Kaskad Predicate Engine v1

**Python package:** \`kaskad_core\`  
**Graph schema:** \`kaskad.predicate-graph.v1\`  
**Plan schema:** \`kaskad.predicate-plan.v1\`  
**Native library:** \`kaskad_predicate_native\` (C17)  
**Status:** Python reference supports DAGs and bounded SCC fixed-point rounds; native C17 supports fail-closed DAG admission and overflow-safe \`Z/mZ\` addition/multiplication.

## Ownership

This engine is separate from \`kaskad_k3\`, which remains the exact radix-1000 positional arithmetic and research corpus. It is also separate from \`kaskad_chirva\`, which generates and validates structural DAG samples. The predicate engine evaluates a caller-supplied, pure evaluator against a typed dependency graph.

Reaper remains the language and host-policy authority. Kaskad supplies graph/domain planning and deterministic predicate evaluation. The Reaper bridge validates the versioned plan envelope and does not execute Kaskad callbacks or grant host capabilities.

## Graph model

Edges are \`DATA\`, \`GUARD\`, \`INVALIDATE\`, \`MOD_RESIDUE\`, and \`FALLBACK\`.

- \`DATA\` passes the source value to the target evaluator.
- \`GUARD\` admits a target only when the source value is exactly \`true\`.
- \`MOD_RESIDUE\` admits a target only when an integer source is congruent to the declared residue in a \`Z/mZ\` or prime-field domain.
- \`INVALIDATE\` creates a transitive stale-node wave when a source value changes between committed epochs.
- \`FALLBACK\` admits a target only when its source value is exactly \`false\`.

Every graph is validated before it is compiled. Node IDs, edge IDs, domains, fan-in/fan-out, source/target references, residue constraints and cycle budgets are checked. Canonical JSON is sorted before SHA-256 hashing, so equivalent input ordering yields the same graph hash.

The compiler identifies strongly connected components and topologically orders the condensation DAG. A cyclic component is accepted only when every member has an explicit positive \`step_budget\`; execution uses synchronous rounds and must reach an unchanged JSON-compatible state within the minimum member budget. A failed round does not replace the prior committed snapshot.

## Algebraic domains

- \`ring_zm\`: integer ring \`Z/mZ\`, including composite moduli.
- \`field_gf\`: finite field \`GF(p^k)\`; \`p\` must be prime. For \`k > 1\`, the descriptor includes a monic irreducible extension polynomial, expressed as low-to-high coefficients.
- \`custom_nt\`: a stable descriptor identified by \`axiom_hash\`. Arbitrary user code is not executed; built-in arithmetic is intentionally unavailable for this kind.

The C17 v1 ABI currently implements overflow-safe ring operations. Extension-field arithmetic is currently in the Python reference path.

## Reaper compatibility

The existing Reaper language authority is unchanged. Its canonical composition operator remains \`::\`. The proposed \`|>\`, \`=>\`, and \`~>\` spellings are not enabled or treated as aliases by this integration. The \`MOST\`/KA presentation layers remain canonical-token projections owned by Reaper. This feature therefore crosses the boundary through the strict plan JSON contract, not through a new parser or an implicit host import.

## Python example

\`\`\`python
from kaskad_core import (
    CascadeEngine, GraphEdge, GraphNode, PredicateGraph, compile_graph
)

graph = PredicateGraph(
    nodes=(GraphNode("source"), GraphNode("commit")),
    edges=(GraphEdge("source", "commit"),),
)
plan = compile_graph(graph)
result = CascadeEngine().run(
    plan,
    lambda node, incoming, external: (
        external["seed"] if node.uid == "source" else incoming["source"] + 1
    ),
    external_inputs={"seed": 41},
)
assert result.values["commit"] == 42
\`\`\`

## Native boundary

The C17 library provides:
- bounded graph-shape validation and deterministic topological ordering for DAGs;
- duplicate/dangling-edge, degree and output-buffer checks;
- explicit rejection of cycles with \`KP_CYCLE_UNSUPPORTED\`;
- overflow-safe modular addition/multiplication without compiler-specific 128-bit types.

The native v1 library does not execute predicates, calculate SCCs, or claim Python parity for cyclic components. Those are follow-up gates, not implied by successful compilation.

## Verification

\`\`\`sh
python -m unittest tests.test_predicates
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
\`\`\`
