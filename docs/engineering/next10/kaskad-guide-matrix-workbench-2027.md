# Kaskad GUIDE Matrix Workbench — NEXT-10

## Outcome

Apply the Classic GUIDE / Matrix Workbench direction to the existing native Kaskad Studio: keep the Reaper `.rpr` expression surface prominent, place the Figure beside it, add immediate Surf / Mesh / Contour view controls, and retain the data inspector and Reaper output dock. Preserve the research-first boundary and existing mathematical source, provenance and proof statuses.

## Known / Inferred / Unknown

- **Known:** `native/studio/src/studio_main.c` is the active C11 Win32/GDI GUI target. The current Plot Engine validates finite XY series, calculates bounds, maps points, supports hit testing and nice ticks. CSV import currently supplies only two numeric columns.
- **Inferred:** A three-zone project / expression / figure composition with a compact bottom dock fits the existing native host without a new UI framework or runtime dependency.
- **Unknown:** The updated Windows executable's real layout, DPI behavior, focus order and repaint performance require the Windows CI build and interactive desktop inspection. A true 3D or matrix contour data model does not yet exist.

## Ten stages

| # | Stage / outcome | Dependency and reason | Acceptance evidence | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|---|
| 1 | Identify the active Studio shell, Plot Engine and existing visual contracts | Avoid editing the alternate shell or scientific source | `studio_main.c`, CMake, workflow, README and UI profile inspected | Keep changes scoped to the active Win32 target | High | Complete |
| 2 | Establish the GUIDE matrix workbench zones | The editor, figure and data/log docks need a stable hierarchy | Responsive project rail, `.rpr` expression editor, figure, data inspector and output dock | Retain the existing Win32/GDI stack and product palette | High | Implemented |
| 3 | Add direct figure-mode controls | Users must switch views without changing or recompiling source | Keyboard-focusable Surf / Mesh / Contour toolbar buttons | Modes must not imply a missing Z-grid | High | Implemented |
| 4 | Render truthful XY projections for each mode | The current input/output contract is finite XY only | Surf filled profile, Mesh sampled stems/nodes, Contour levels and interpolated crossings | Describe these as 2D profile views, not 3D surfaces | High | Implemented |
| 5 | Register layout and figure-mode UI contracts | Keep visible UI and Reaper UI profile aligned | `integrations/reaper/research_ui_profile.rpr` declares regions and modes; `tests/reaper_research_ui_profile.rpr` asserts the XY-only boundary | Unknown modes, including `surface-3d`, remain rejected | High | Implemented |
| 6 | Update native Studio operating documentation | Avoid overstating current scientific plotting capability | README documents layout, mode semantics and Z-grid limitation | Keep future work explicitly separate | High | Implemented |
| 7 | Compile portable Plot Engine and Windows Studio targets | Catch C11 and Win32 compiler errors | Existing Scientific Studio workflow builds Release on Ubuntu and Windows | Windows desktop compiler is not available in this task runtime | High | Ready for CI |
| 8 | Run native CTest and Reaper profile checks | Validate portable plotting behavior and UI contract parsing | Existing CTest plus `ui/reaper_ui_ux_v1.rpr` execution in the repository's language harness | Do not substitute engineering tests for mathematical proof | High | Ready for CI |
| 9 | Inspect real Windows layout, keyboard focus and 100k-point redraw | Source-level review cannot establish actual desktop behavior | Windows screenshot/smoke review at supported DPI and small/large viewports | Interactive Windows desktop not available in this task runtime | Medium | Pending |
| 10 | Resolve CI/review findings and merge only after gates pass | Delivery must preserve branch and source provenance | Green checks, no unresolved review findings, PR merge decision | Keep PR open if visual or build gates fail | High | Pending |

## Implementation boundary

Surf is a filled XY profile, Mesh is a sampled XY stem view, and Contour shows horizontal levels with interpolated XY crossings. These modes are useful 2D projections of the current data contract. They are not a full 3D surface renderer or a contour map over a matrix. Implementing those later requires a bounded Z-grid input contract and a separate renderer; it must not be inferred from these UI controls.

No theorem, proof, axiom, definition, research claim or epistemic status is modified by this UI task.
