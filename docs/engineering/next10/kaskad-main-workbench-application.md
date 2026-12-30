# Kaskad Main Workbench — NEXT-10

**Date:** 2026-12-30  
**Branch:** `fix/kaskad-native-build-and-python-contracts`  
**Outcome:** Deliver a native desktop research workbench that makes the canonical K3 claim registry and its sources directly inspectable alongside the existing exact arithmetic and hash-chained research ledger.

## Evidence frame

- **Known:** `src/kaskad_k3/workbench_studio.py` is the packaged Tk/ttk application entrypoint and already provides exact K3 arithmetic, coefficient inspection, local history, preferences and a persistent hash-chained research ledger.
- **Known:** `docs/K3_CLAIM_REGISTRY.json` is the canonical 146-record registry; `schemas/k3-claim-registry.v1.schema.json` defines its data contract.
- **Known:** `src/kaskad_k3/review_frontier.py` builds a deterministic, read-only review queue and rejects duplicate IDs, missing dependencies and cycles.
- **Known:** `src/kaskad_k3/research_workspace.py` explicitly preserves the distinction between computation, research evidence and proof.
- **Inferred:** The largest user-facing gap is not another calculator; it is the absence of a navigable desktop projection over canonical claims, dependencies and cited source documents.
- **Unknown:** Whether every source path in the registry points to a present Markdown document on every packaged installation; the UI must handle missing sources and let the user select a checked-out repository.
- **Non-goals:** No theorem editing, automatic status promotion, proof automation claims, generic productivity suite, audio/DSP engine, or duplicate claim database.

## Ten-stage forecast

| # | Stage / outcome | Dependency and acceptance gate | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|
| 1 | Inspect actual Workbench entrypoint, claim registry, schemas and review services | Source inspection confirms current tabs and read-only registry APIs | Existing app is larger than a single calculator; keep current entrypoint | High | Verified |
| 2 | Define one read-only claim-registry adapter | `load_claim_registry()` checks Kaskad/K3/schema identity, required claim fields and the graph via `build_review_frontier`; regression test covers missing dependency rejection | A registry may contain stale/missing source links; preserve status and show source errors | High | Implemented |
| 3 | Add claim explorer tab to main Workbench | Native `Claim Registry` tab searches/filters the canonical registry and displays statement, kind, status, scope, review and dependencies | Large statements need scrollable detail widgets | High | Implemented |
| 4 | Add source-document drill-through | Read-only source viewer resolves the source under the selected checkout, rejects traversal and unsupported/missing files | Missing source paths remain visible in claim details | High | Implemented |
| 5 | Add review-frontier summary and blocked-dependency view | Existing `build_review_frontier` supplies ready/blocked counts; application labels it as review planning only | A frontier is review ordering, not proof status; label explicitly | High | Implemented |
| 6 | Add repository-root discovery and explicit selection for source installations | Application detects source checkout, supports explicit local folder selection, validates registry, and remembers selected path | Packaged wheel may not include docs; show clear empty state | Medium | Implemented |
| 7 | Extend existing workbench regression suite | Tests cover canonical claim count, unique IDs, preserved statuses, frontier semantics and unknown dependency rejection | Keep exact source material immutable | Medium | Implemented; CI queued |
| 8 | Integrate with the existing calculator and hash-chained evidence ledger | Arithmetic, Research Ledger and Claim Registry share one existing Tk app shell; prior ledger actions remain reachable | UI layout/theme rebuild can drop selection; restore via stable IDs | Medium | Implemented |
| 9 | Update README, architecture map and app operating guide | README and ARCHITECTURE document launch routes, canonical data, read-only registry/source viewer and epistemic limits | Do not claim theorem/proof validation the UI does not perform | High | Implemented |
| 10 | Run pytest, native CMake/CTest CI, inspect PR diff and refresh forecast | PR #623 is open and mergeable; Python 3.12 and Native CMake/CTest jobs were created but remained queued at last check | Windows-specific GUI remains a separate target validation | Medium | In progress |

## Acceptance invariants

1. Claims are loaded from `docs/K3_CLAIM_REGISTRY.json`; the UI never edits or copies them into a second store.
2. The registry loader validates the dependency graph with the existing review-frontier service.
3. Evidence status is displayed verbatim and never inferred from computation or a green CI check.
4. Source paths must resolve inside the selected Kaskad checkout; no path traversal or network fetch.
5. Missing repository/source data is an explicit UI state, not an empty or fabricated registry.
6. Existing arithmetic and research-ledger actions remain reachable and unchanged.


## Current delivery snapshot — 2026-12-30

Implemented on PR #623 (`fix/kaskad-native-build-and-python-contracts`):

- Native application now exposes Arithmetic, Research Ledger and Claim Registry in one shell.
- The canonical claim registry is loaded as a read-only projection; 146 records and the existing frontier are preserved.
- The 38 unique Markdown source paths were checked against the branch tree; all exist.
- Structural inspection found 146 unique claim IDs, no missing dependency IDs and no dependency cycle.
- Regression tests, the Python suite and full native CMake/CTest acceptance jobs are in the branch but are **not yet verified**; GitHub Actions jobs were still queued at the latest inspection.

The desktop UI has not been interactively launched in a graphical session here; Windows-specific visual and DPI behavior therefore remains unverified.
