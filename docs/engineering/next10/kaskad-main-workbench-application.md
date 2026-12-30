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
| 2 | Define one read-only claim-registry adapter | Loader checks schema identity, unique IDs, status vocabulary and dependency graph via existing review frontier | Registry may contain stale/missing source links; preserve status and show source errors | High | Ready |
| 3 | Add claim explorer tab to main Workbench | Search/filter 146 claims; show statement, kind, status, scope, review and dependencies | Large statements need scrollable detail widgets | High | Predicted |
| 4 | Add source-document drill-through | Resolve source under selected Kaskad root only; reject traversal; open read-only viewer | Sources missing in source archive; expose exact path and keep claim visible | High | Predicted |
| 5 | Add review-frontier summary and blocked-dependency view | Existing `build_review_frontier` returns ready and blocked counts without mutating claims | A frontier is review ordering, not proof status; label explicitly | High | Predicted |
| 6 | Add repository-root discovery and explicit selection for source installations | Validate root by presence of the canonical registry and remember selected path | Packaged wheel may not include docs; show clear empty state | Medium | Predicted |
| 7 | Extend existing workbench regression suite | Verify 146-record load, stable IDs/statuses, frontier integrity, invalid source path behavior | Keep exact source material immutable | Medium | Predicted |
| 8 | Integrate with the existing calculator and hash-chained evidence ledger | Three tabs share one app shell; ledger retains autosave and chain verification | UI layout/theme rebuild can drop selection; restore via stable IDs | Medium | Predicted |
| 9 | Update README, architecture map and app operating guide | Launch steps and canonical-source boundaries match the implementation | Do not claim theorem/proof validation the UI does not perform | High | Predicted |
| 10 | Run pytest, native CMake/CTest CI, inspect PR diff and refresh forecast | PR checks green; no source/claim mutation; packaged launch instructions verified | Windows-specific GUI remains a separate target validation | Medium | Predicted |

## Acceptance invariants

1. Claims are loaded from `docs/K3_CLAIM_REGISTRY.json`; the UI never edits or copies them into a second store.
2. The registry loader validates the dependency graph with the existing review-frontier service.
3. Evidence status is displayed verbatim and never inferred from computation or a green CI check.
4. Source paths must resolve inside the selected Kaskad checkout; no path traversal or network fetch.
5. Missing repository/source data is an explicit UI state, not an empty or fabricated registry.
6. Existing arithmetic and research-ledger actions remain reachable and unchanged.
