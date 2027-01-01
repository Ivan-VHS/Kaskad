# Kaskad — Application Modularization v1

**Product boundary:** Kaskad research corpus and reproducible computation library  
**Portfolio task:** `2027-01-01-application-modularization`  
**Status:** canonical target map created; source migration is not yet claimed complete.

## User-facing product

Keep the complete Kaskad experience intact. The user reaches the product through: Canonical research manuscripts; Reaper research modules; Exact finite arithmetic tests. The internal modules below are ownership boundaries, not separately installed apps or disconnected user workflows.

## Canonical module ownership

| Module | Responsibility | Owns | Contract |
|---|---|---|---|
| `mathematical-foundations` | Own primitive definitions, notation, assumptions and canonical finite base-1000 arithmetic semantics. | K3 definitions, radix representation, arithmetic rules | canonical mathematics specification |
| `formal-claims` | Own theorem/claim statements, dependencies, proof obligations, counterexamples and current proof status. | claim registry, proof obligations, counterexamples | claim/proof record schema |
| `theory-bridges` | Own typed, explicit connections between independently defined mathematical domains without forcing them into one axiom system. | bridge declarations, mapping conditions | theory bridge contract |
| `reference-computation` | Own exact finite reference implementations and reusable computational models for stated assumptions. | reference algorithms, exact arithmetic results | reference computation API |
| `reproducible-experiments` | Own test vectors, experiments, result provenance and reproducible finite-case evidence. | experiment manifests, input/output vectors, result records | experiment manifest schema |
| `research-library` | Present the complete research corpus while keeping manuscripts and machine-readable records in their canonical source modules. | catalog, navigation, research exports | research index contract |

Implementation roots currently identified: `src/`, `docs/`, `tests/`, `config/`. Machine-readable ownership is recorded in `config/application-modules.v1.json`.

## Canonical data and compatibility

- Public APIs, ABI, schemas and stable identifiers remain canonical under their current owners.
- Mathematical definitions, notation, assumptions, theorem statements and versioned theory-bridge contracts remain canonical research sources.
- Base-1000 cascade numbers, finite cases, bridge examples and computational result datasets remain owned by the mathematical domain that defines them.
- Experiment parameters and research display preferences remain separate from theorem definitions and are stored with reproducible run metadata.
- Manuscript revisions, claim/proof-obligation status, experiment records and publication history remain linked by stable identifiers.
- Every computed result retains code revision, definition version, exact inputs, arithmetic mode and execution environment provenance.
- Old entry points are not renamed or deleted during this initial inventory. Exact aliases are registered only after caller and entry-path discovery; none are guessed.
- Once identified, a legacy name becomes a temporary thin facade to the canonical module. It must not keep independent state or duplicate behavior.

## Migration order

1. Inventory actual files, callers, settings stores, serialized formats, generated outputs and entry points.
2. Consolidate one responsibility at a time behind its canonical public contract.
3. Route known old names through compatibility facades and migrate internal callers.
4. Verify normal, boundary, failure, persistence, restart and recovery parity.
5. Retire superseded implementations and aliases only after every cleanup gate is evidenced.

## Cleanup gate

Do not delete implementation code, user data, content, settings, project files or history in this phase. Physical cleanup requires no live callers, migrated external consumers, passing parity tests, validated persistence, tested rollback and updated builds/CI/docs/packages. Every retirement must record deleted paths, successor module and verification evidence.

The portfolio-wide rules are maintained in [Reaper's modularization standard](https://github.com/Ivan-VHS/Reaper/blob/main/docs/APPLICATION_MODULARIZATION_PORTFOLIO_STANDARD_V1.md). The schema is [application-modules.v1.schema.json](https://github.com/Ivan-VHS/Reaper/blob/main/schemas/application-modules.v1.schema.json).

## Existing local task-path compatibility

This repository's current local portfolio workflow still consumes `config/.portfolio/task.json`. It is retained as a temporary compatibility mirror of the canonical root `.portfolio/task.json`; its pre-migration content is archived under `config/.portfolio/history/`. Remove this path only after the workflow and all callers migrate and CI verifies the root path exclusively.
