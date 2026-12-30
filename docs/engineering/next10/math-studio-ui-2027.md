# Kaskad Math Studio 2027 UI — NEXT-10 forecast

**Task:** Refresh the existing native Win32 scientific studio UI to the 2027 black / white / yellow design direction while preserving its current computation and host boundaries.

## Known / Inferred / Unknown

- **Known:** `native/studio/src/studio_main.c` owns the Win32 shell. It already provides Reaper source open/save/run, CSV import, demo plotting, a data panel, plot surface, and output console.
- **Known:** The portable Plot Engine has its own C tests; the Win32 desktop target is built only on Windows.
- **Known:** Kaskad treats mathematical source material as authoritative and keeps finite computation distinct from formal proof.
- **Inferred:** The supplied concept is a visual direction, not a license to add new mathematical operations or promote computed output to proof status.
- **Unknown:** Final font rasterization, DPI scaling and owner-drawn button appearance on the user's Windows host until a Windows build/run is performed.

## Ten project-specific stages

| # | Stage / outcome | Dependency and acceptance gate | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|
| 1 | Audit the existing Win32 shell and contracts | Inspect controls, event routes, Reaper CLI boundary, CSV import, plot engine, CMake and local instructions | Source may be Windows-only; preserve current APIs | High | Verified |
| 2 | Lock visual tokens and interaction treatment | Black page, graphite surfaces, white text, solar-yellow primary action, neutral borders | Avoid palette drift and fake depth | High | Verified |
| 3 | Separate application header from action toolbar | Header paint and toolbar have distinct rows; title and status remain readable | Small-window overflow; keep minimum tracking size | High | In progress |
| 4 | Owner-draw the toolbar controls | All six existing buttons retain their command IDs and receive clear active/disabled/focus states | GDI resource lifetime; restore selected objects and delete temporary resources | Medium | Ready |
| 5 | Rebalance workspace geometry | Left project pane, editor/plot split, lower data/output panels remain visible at minimum supported size | Windows DPI and font metrics need host validation | Medium | Ready |
| 6 | Preserve existing scientific workflows | Open, save, Reaper F5, CSV import, demo plot, clear output and point inspection continue through the existing handlers | No new computation or implicit project mutation | High | Ready |
| 7 | Verify portable plot engine | Configure/build CMake target and run CTest; all numerical/plot tests pass | Win32 shell is excluded on non-Windows hosts | High | Ready |
| 8 | Verify Windows GUI build and visual behavior | Windows CI or host build compiles the native app; inspect 100%, 125% and 150% DPI | No Windows desktop host in this session; keep this gate explicit | Low | Blocked pending Windows |
| 9 | Document UI scope and capability boundaries | State that this is an existing native scientific shell; no kernel, telemetry, new language runtime or proof semantics are implied | Prevent screenshot from being mistaken for feature evidence | High | Ready |
| 10 | Review branch, PR and refreshed forecast | Diff has only intended UI/doc changes; tests and CI evidence are attached | Merge remains a separate maintainer action | High | Predicted |

## Execution record

- Forecast created before implementation.
- Changes are presentation-only: toolbar drawing, label treatment, geometry, and palette.
- The Reaper execution route, CSV parsing, plot engine and output handling are not intentionally changed.
- The Windows-native compile/visual gate remains pending until a Windows runner or host reports it.
