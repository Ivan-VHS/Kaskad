# Kaskad Claim Graph Workspace v1

**Status:** Reaper-side view model and semantic native UI scene authored; native host rendering and canonical JSON loading remain pending integration.

## Composition

The scene in `ui/kaskad_claim_graph_scene_v1.rpr` follows the reference's three-region workbench composition:

| Region | Intended role | Data binding |
|---|---|---|
| Dark top bar | KASKAD identity, K3 project context, canonical/read-only state | `claim_graph.header`, `claim_graph.project`, `claim_graph.source_state` |
| Left navigation | Graph, Claims, Sources, Integrity routes and search | `claim_graph.navigation`, `claim_graph.filters.query` |
| Main workspace | Light graph canvas, selected claim, legend, summary and filtered claim rows | `claim_graph.neighborhood.layout`, `claim_graph.visible_claims[]`, `claim_graph.summary` |
| Right inspector | Details, relations, source and evidence record | `claim_graph.inspector.selected`, `claim_graph.inspector.dependencies[]`, `claim_graph.inspector.dependents[]` |
| Bottom dock | Direct incoming/outgoing links for the selected claim | `claim_graph.relations` |
| Status bar | Graph provenance and structural-state label | `claim_graph.status` |

The declared wide geometry is 16:9, with a minimum viewport of 1180 × 760, a 58 px top bar, 224 px navigation rail, 320 px inspector and 184 px bottom dock. Spacing uses 4 px increments, minimum interaction targets are 44 px and selected nodes use signal yellow.

## View-model functions

`reaper/claim_graph_view.rpr` accepts the canonical graph as explicit record arrays: node tuples are `[id, kind, evidence_status, source, proof_reference]`; edge tuples are `[from, to, relation]`; topological order is a list of claim IDs.

It provides bounded model validation, duplicate-ID and unresolved-endpoint rejection, exact relation checking, topological/cycle screening, search/filter, status distributions, unique source paths, direct-neighbour navigation, inspector records, graph summary and a single projection record for host binding.

The expected source is `docs/K3_CLAIM_DEPENDENCY_GRAPH.v1.json`; its schema fields and projection keys are named in `claim_graph_view_source_descriptor()`. The current Reaper module does not itself parse JSON. A native host adapter must read this file as data and supply the arrays to the view-model functions.

## Interaction and safety contract

Visible actions are limited to navigation, filtering, selecting a claim/tab, refreshing the view, opening a source and copying an ID. The scene maps each action to an explicit capability. Clipboard writes require confirmation. No action edits a claim, proof, source citation or evidence status.

The visible relationship remains `registry_dependency_reference`: `from` is the referenced dependency and `to` is the dependent claim. The graph's acyclic/topological checks are structural data validation only. They must not be labelled SAT, theorem proof or independent proof review.

## Rendering boundary

`frameworks/native_ui_scene_v1.rpr` defines a semantic scene contract only. Pixels, native window creation, OS accessibility integration and device-specific effects belong to a selected native host. The existing Kaskad Win32 Workbench has not yet been adapted to load this Reaper scene. Consequently this delivery contains the view/scene source and its regression suite, not a running standalone graph window.

## Verification

`tests/kaskad_claim_graph_scene_checks.rpr` covers graph structure, filters, status counts, edge direction, selected-claim inspector, action capabilities and layout tokens. The pinned Reaper CI workflow parses/type-checks and executes the suite on both the reference and VM engines. The CI result and host-level rendering remain separate verification evidence.
