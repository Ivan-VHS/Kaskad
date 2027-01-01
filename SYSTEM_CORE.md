# Kaskad — System Core

**Canonical graph:** `.architecture/system-core.v1.json`  
**Schema:** `.architecture/system-core.v1.schema.json`  
**Validation:** `python tools/validate_system_core.py`

The manifest contains the migrated 100-item architecture register as ten subsystem-owned requirement groups. Original acceptance, status and evidence data remain attached to their owning modules; this is traceability, not a completion score.

This repository is organized as a domain-owned modular monolith. The composition root coordinates the subsystems below; it does not reimplement their algorithms or absorb responsibilities owned by another project.

## Composition root

`composition` is the sole declared composition entrypoint. Every subsystem must be reachable through its dependency graph; cyclic dependencies are rejected.

## Owned subsystems

### `exact-domain`

K3 domain representation, canonical arithmetic and parsing.

Sources: `src/kaskad_k3/core.py`, `native-k3/Sources/K3Core/k3_parser.c`

Verification: `tests/test_core.py`
### `predicate-graph`

Validated predicate DAGs and bounded deterministic evaluation.

Sources: `src/kaskad_core/predicates.py`

Verification: `tests/test_core.py`
### `evidence-and-proof-boundary`

Separating computational evidence, formal proof and conjectural claims.

Sources: `docs/KASKAD_MATHEMATICAL_COMPUTATIONAL_CORE.md`, `docs/SCIENTIFIC_QUALITY_TAXONOMY_AND_EVIDENCE_STANDARD.md`

Verification: `tests/test_core.py`
### `research-workflow`

Research task lineage, reproducible execution and review status.

Sources: `reaper/research_workflow_core.rpr`

Verification: `reaper/test_research_workflow_core.rpr`

## Lifecycle and evidence

Initial state: `cold`. Readiness is granted only after required dependencies complete their own initialization and verification. The validator checks module identity, dependency closure, cycle freedom, lifecycle references and the existence of every declared source and test file.

## Architecture authority

The system-core graph is the active source of subsystem ownership, dependency order, lifecycle and evidence references. Older numbered catalogues and rule registers are historical input, not independent backlogs or completion scores. A future capability belongs in the owning subsystem with a versioned contract and executable verification; it is not added as another top-level checklist item.

## Boundaries

- The composition root orchestrates owned modules; it does not duplicate their domain algorithms.
- Cross-repository capabilities are consumed through versioned contracts and explicit adapters, never shared mutable state.
- A declared capability is not evidence of execution, hardware access, safety, or production readiness.
