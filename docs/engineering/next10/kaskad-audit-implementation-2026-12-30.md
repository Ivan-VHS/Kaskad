# Kaskad audit implementation — NEXT-10

**Date:** 2026-12-30  
**Branch:** `fix/kaskad-native-build-and-python-contracts`  
**Scope:** Apply the technically valid parts of the supplied Kungen/Kaskad audit without changing mathematical source material or expanding Kaskad into an audio/DSP or generic monitoring product.

## Evidence frame

- **Known:** The root CMake graph adds `native/k3` before `native/studio`; Studio previously declared another target named `kaskad_k3_native`.
- **Known:** `pyproject.toml` repeated `[project.optional-dependencies]` and repeated metadata assignments, so the package metadata was not a valid canonical project configuration.
- **Known:** CI installed the `test` extra but invoked unittest discovery instead of the pytest runner used by the repository quick-start; this skipped module-level pytest functions.
- **Known:** Root CMake includes K3, predicates, search, function access, research workbench and Studio. The native Win32 GUI is platform-gated; portable tests are available on Linux.
- **Inferred:** Running the full root CMake graph in CI will expose target-registration and portability defects that Python-only CI cannot detect.
- **Unknown:** Whether all current native C targets compile warning-clean on the hosted Ubuntu image; this is intentionally delegated to the new CI gate.

## Ten-stage forecast

| # | Stage / outcome | Dependency and evidence gate | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|
| 1 | Reconcile supplied audit with repository ownership and actual tree | `AGENTS.md`, `ARCHITECTURE.md`, CMake graph and source inspection; reject non-Kaskad audio/DSP assumptions | A stale audit may describe a different revision; use checked-in contracts | High | Verified |
| 2 | Repair Python package metadata | One `[project]` table owns metadata; one optional-dependencies table; package install succeeds in CI | Packaging backend may expose further metadata errors | High | Implemented |
| 3 | Remove duplicate K3 library ownership in Studio | Root graph registers `kaskad_k3_native` once; standalone Studio configure still creates it | Standalone CMake may need a follow-up include-path adjustment | High | Implemented |
| 4 | Make Python CI execute the real pytest suite | CI command is `python -m pytest -q`; unittest classes remain pytest-discoverable | Existing tests may expose latent failures | High | Implemented |
| 5 | Add full portable native configure/build/test gate | `cmake -S . -B build`, `cmake --build`, `ctest` all pass | Linux build failures are surfaced as genuine follow-up defects | High | Implemented |
| 6 | Validate the PR CI result and repair root causes | PR #623 opened; K3 reference checks and repository governance run IDs were created but remained queued at the last inspection | Hosted-runner queue or third-party action outages; retain failing logs and report | Medium | In progress |
| 7 | Check arithmetic boundary and canonical-encoding regression coverage | Existing K3 tests cover signed arithmetic, canonical syntax, bounds and round trips; extend only where uncovered | Do not alter mathematical definitions or promote computation to proof | Medium | Predicted |
| 8 | Check K3/Studio single-owner linking and target graph | Build output and target list show one K3 implementation linked into workspace | Platform-specific Win32 path requires Windows CI evidence | Medium | Predicted |
| 9 | Review performance and memory bounds in native hot paths | Existing benchmark target plus source inspection; measurements carry machine/compiler context | No claim of hard real-time behavior without measurement | Low | Predicted |
| 10 | Reconcile architecture map, evidence ledger and next forecast | Docs state actual portable vs Win32 targets and actual test commands | Keep documentation limited to verified capabilities | High | Predicted |

## Implemented changes

- `pyproject.toml`: normalized project metadata into one valid `[project]` table and one `[project.optional-dependencies]` table.
- `native/studio/CMakeLists.txt`: reuse the existing root K3 target; create it only for a focused standalone Studio build.
- `.github/workflows/ci.yml`: run pytest and add a complete portable root CMake/CTest job.

## Verification

The GitHub Actions PR run is the executable acceptance gate. PR #623: https://github.com/Ivan-VHS/Kaskad/pull/623. At the latest inspection, run 52815771161 (K3 reference checks) and run 52815771481 (Repository Governance) were queued. The TOML structure was separately parsed locally with Python 3.11 `tomllib`; no package install, pytest suite, CMake build or CTest result is claimed yet.
