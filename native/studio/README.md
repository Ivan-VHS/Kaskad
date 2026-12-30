# Kaskad Studio Desktop v1

This is the first native desktop host target for Kaskad Studio.

## Native desktop surfaces

The native Studio shell uses a GUIDE-inspired matrix workbench composition:

- **Project / library rail:** research sources, datasets, experiments, figures and evidence navigation, including the dense/sparse matrix, statistics, adaptive ODE and optimization modules.
- **Expression Flow / .rpr:** the editable Reaper source surface with open, save and F5 execution.
- **Figure 01:** a native GDI figure window with immediate **Surf**, **Mesh** and **Contour** view selection.
- **Data Inspector:** bounded preview of the first two numeric CSV columns.
- **Reaper Output:** the bottom execution log and process result surface.

The command strip separates source actions from figure modes. Section captions, monospace source/data areas, selected-mode state and visible keyboard focus keep the work zones readable without decorative motion or glow.

The UI uses Win32 controls and GDI; there is no embedded browser. Reaper owns scientific operations. C11 host code owns windowing, process integration, CSV preview and plot viewport geometry. The native host remains a presentation and bounded inspection layer; it does not replace mathematical source records or proof review.

## Reaper process contract

The desktop host invokes the Reaper command installed on the machine. The default command is py.exe -3 -m reaper --engine treewalk --steps 1000000. Install the Reaper CLI and Python launcher, then open a saved .rpr file and press RUN / F5. The currently documented Reaper reference runtime is a compatibility execution path; this does not imply native AOT parity.

## CSV import v1

The import path is bounded to UTF-8/ASCII-compatible numeric text up to 4 MiB and 100,000 rows. It reads the first two comma- or semicolon-separated numeric columns, skips headers and non-numeric rows, previews up to 24 entries, and creates a line series. Quoted CSV, dates, categories, multiple files, streaming and data joins are not in this increment.

## Plot Engine and figure modes

plot_engine.h exposes finite-value validation, automatic bounds, degenerate-range expansion, coordinate transforms, hit-testing and nice axis ticks. It does not mutate source arrays.

The figure toolbar offers three immediate views over the same validated **finite XY series**:

| View | Current rendering |
|---|---|
| **Surf** | Filled area profile between the XY line and a clamped zero baseline. |
| **Mesh** | Sampled vertical stems and nodes along the XY profile. |
| **Contour** | Five horizontal levels with linearly interpolated XY crossings. |

These names describe useful 2D profile projections, not a 3D surface or a true matrix contour map. The current CSV contract imports only two numeric columns (X and Y); it has no Z-grid or matrix-surface data model. A true 3D Surf/Mesh/Contour implementation requires a bounded Z-grid contract and a separate 3D plotting backend, and is intentionally not claimed here.

The figure redraws synchronously on mode selection and after data import. 3D rendering, linked brushing, scene serialization, zoom/pan and export formats remain follow-on work.

## Build and verification

Configure and run tests on any C11 host:

~~~sh
cmake -S native/studio -B build/studio
cmake --build build/studio --parallel
ctest --test-dir build/studio --output-on-failure
~~~

On Windows, CMake additionally builds the kaskad_studio GUI executable. A successful Windows Scientific Studio workflow uploads the executable as the kaskad-studio-windows-x64 artifact. The CI build is the compiler gate for that target; this session has not run the binary on an interactive Windows desktop.


## Kaskad Studio shell styling

The native Win32 shell uses the shared black, white and yellow workspace hierarchy. The header, command strip and work area occupy separate vertical bands so controls do not overlap the Kaskad product lockup. The command strip uses owner-drawn controls: RUN receives the high-emphasis yellow treatment and the selected Surf/Mesh/Contour mode has a clear active state. The sidebar lists the Reaper compute modules (typed arrays, dense and sparse matrices, statistics, adaptive ODE and bounded optimization). The C11 Plot Engine and Win32 renderer remain native; no browser shell is embedded.

The Windows build requires the work-surface brush token C_WORK. Build and verify the executable through the Windows job in .github/workflows/scientific-studio.yml.


## Scientific Studio v2 desktop layout

The Windows shell is a native Win32/GDI application (no embedded HTML/CSS/JS runtime). Its workspace follows the Kaskad Studio v2 reference layout: custom dark header and window controls, nine white/yellow mode tiles, a full-width command strip, project/workspace/module navigator, multi-tab Reaper editor, native Lotka–Volterra chart, console/history, results table, help pane, and a segmented status footer. The sample workspace is included as an editable starting point; Open, Save, Run/F5 and CSV import remain native actions.

The Win32 target is installed by CMake to the package root so the Windows workflow can create Kaskad-Studio-windows-x64.zip after the Release build and CTest gates pass.

## Kaskad Mat Studio — exact K3 workspace

The native Studio v2 shell includes an exact K3 calculation strip below the command
bar. It is backed by the canonical native radix-1000 integer engine in
`native/k3` and supports addition, subtraction, multiplication and comparison
of canonical K3 integer words. Inputs are ASCII-first (for example `1k`,
`1k1` and `50k0k1`); malformed and non-canonical words are rejected.

The portable `kaskad_studio_k3_workspace` adapter is built on all C11 hosts and
has a focused CTest target. The Windows GUI links this adapter while keeping the
existing Studio v2 navigation, editor tabs, data workspace, plot view, results,
history, help and status footer intact.

A calculator result is a finite computation, not a mathematical proof, an
independent review or a change to any Kaskad claim status.
