# NEXT-10 — Kaskad Worksheet and Matrix Lab

**Task date:** 2026-12-25
**Base revision inspected:** e3ea59752b763a64b643a95976458f457ca9e457
**Working branch:** feat/kaskad-sheet-matrix-workbench-2026-12-25

## Known / Inferred / Unknown

- **Known:** desktop/kaskad_desktop.py delegates to desktop/workbench_studio.py, which owns canonical K3 arithmetic, DPI behavior, theme preferences, coefficient visualization and session history. Existing tests/test_workbench_studio.py protects its calculator contract.
- **Inferred:** a bounded sheet, matrix lab and finite-data plot fit as central notebook pages without replacing the Studio shell or K3 API.
- **Unknown:** whether the hosted Windows runner can compile Inno Setup and launch the frozen Tk GUI for smoke testing. GitHub Actions must establish this.

## Ten-stage rolling forecast

| # | Stage | Acceptance evidence | Confidence | Status |
|---:|---|---|---|---|
| 1 | Reconcile latest main and preserve desktop entry point | Current Studio and tests inspected | High | Verified |
| 2 | Freeze K3-specific scope | Design contract; no parity claims | High | Verified |
| 3 | Add bounded 20 × 12 worksheet and formula grammar | Cell bounds, references, cycles, persistence, CSV | Medium | Implemented in branch |
| 4 | Add finite matrices and integer plot projection | 8 × 8 matrices, 5 × 5 determinant cap, 2–2,000 plot points | High | Implemented in branch |
| 5 | Bundle research sources for offline Windows use | PyInstaller data bundle and frozen path | Medium | Configured; CI pending |
| 6 | Compile per-user x64 Inno Setup installer | Stable AppId, shortcuts and uninstaller | Medium | Configured; CI pending |
| 7 | Run canonical tests and package builds | Pull-request Actions results | High | Awaiting CI |
| 8 | Smoke-test silent install, launch and uninstall | Windows runner evidence | Medium | Awaiting Windows runner |
| 9 | Publish checksum and Setup EXE in a versioned Release | All build jobs pass on matching tag | High | Blocked on CI and tag |
| 10 | Review PR and verify published assets | Merge checks and final asset URLs | High | Awaiting review |

## Verification boundary

The canonical test suite, frozen Windows application, Inno Setup compilation and installer install/launch/uninstall checks remain unverified until the PR Actions run completes. A configured workflow or source commit is not evidence of a built binary.