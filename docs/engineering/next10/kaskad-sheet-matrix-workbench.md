# NEXT-10 — Kaskad Sheet and Matrix Workbench

**Task date:** 2026-12-25  
**Base revision inspected:** `860b205bf14c5eba88acc3731d80e665753646cf`  
**Working branch:** `feat/kaskad-sheet-matrix-workbench-2026-12-25`  
**Requested outcome:** restore and extend the Kaskad desktop Workbench with bounded spreadsheet/matrix features and a Windows installer/release path.

## Known / Inferred / Unknown

- **Known:** Kaskad owns the K3 mathematical corpus and exact reference API. `desktop/kaskad_desktop.py` is the selected Workbench entrypoint. The existing desktop workflow already uses PyInstaller on Windows, Linux and macOS. The Python test `tests/test_desktop_workbench.py` imports `evaluate_k3_operation` which was missing from the inspected source. Native C11 Plot Engine and Win32 Studio targets are separate products and are not repurposed.
- **Inferred:** a bounded K3-only sheet and matrix lab is a coherent research-workbench extension; it is not full Excel/MATLAB parity.
- **Unknown:** whether the final Windows runner can compile the Inno Setup script and launch the packaged Tk GUI under its hosted desktop environment. Only the Actions job can establish that evidence.

## Ten-stage rolling forecast

| # | Stage / outcome | Dependency and acceptance evidence | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|
| 1 | Inspect repository ownership, entrypoint, tests and release workflow | `AGENTS.md`, architecture, app and workflow reviewed | Hidden product boundary; keep scope K3-specific | High | Verified |
| 2 | Freeze v0.3.0 feature contract and explicit non-goals | This forecast and Workbench design doc define bounded inputs/outputs | Avoid accidental general-purpose scripting | High | Verified |
| 3 | Restore calculator helper and implement sheet/matrix/plot workflows | Canonical K3 API calls only; existing app entrypoint retained | UI-only host must not become alternate math core | Medium | Implemented locally |
| 4 | Validate formula grammar, cell references, workbook persistence and bounds | 12 local helper checks; canonical API and CI validation still pending | Malformed/cyclic references; fail closed | High | Local checks passed (stub API) |
| 5 | Integrate documentation into the installed offline application | Workflow config adds the documentation tree to the frozen Windows build | Frozen path differs from source path; test via Windows smoke | Medium | Configured; CI pending |
| 6 | Add Inno Setup x64 install/uninstall definition | Per-user `.iss` installer and workflow compile/smoke steps committed | Tool availability on runner; install via Chocolatey | Medium | Configured; CI pending |
| 7 | Run repository CI and Windows standalone build | PR Actions run must confirm canonical package and Windows build | Missing native Windows desktop in local container | High | Awaiting PR CI |
| 8 | Run silent installer, GUI process and uninstall smoke test | Committed workflow checks install, process survival and uninstall | Hosted runner display policy; report failure rather than assume | Medium | Awaiting Windows runner |
| 9 | Publish checksums and attach `.exe` installer to versioned GitHub Release | Release tag pipeline is configured; requires all build jobs to pass | A branch/PR is not a release tag; no false release claim | High | Blocked on tag and CI |
| 10 | Review diff, branch protection, CI and release evidence; refresh next horizon | PR checks and final release asset URLs must be inspected | Existing branch protection/review may block merge | High | Awaiting PR review |

## Acceptance gates

- Existing calculator API tests pass against the canonical K3 package in GitHub Actions.
- Spreadsheet formulas operate only on canonical K3 integers and reject circular/out-of-bounds references.
- Matrix shape/size contracts and determinant bounds are enforced.
- The main app launches from the source entrypoint and from the frozen executable.
- Windows installer installs to a per-user directory and passes launch/uninstall smoke tests.
- No mathematical source document, theorem, claim state, proof, citation or ID is changed.
- No claim of Windows binary/release completion is made before Actions or Release assets prove it.

## Local implementation evidence

- `python -m py_compile desktop/kaskad_desktop.py`: passed in the implementation container.
- Five calculator operation-contract checks and twelve pure helper checks passed with a temporary test stub for the `kaskad_k3` API. This is a UI/contract harness, not a canonical package test.
- The true repository suite, frozen Windows GUI, Inno Setup compilation and installer install/launch/uninstall checks remain unverified until the pull-request Actions run completes.
