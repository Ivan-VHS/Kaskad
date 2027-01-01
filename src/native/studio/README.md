# Kaskad Studio Desktop v1

This is the first native desktop host target for Kaskad Studio.

## Native desktop surfaces

- Project navigator / source entry list.
- Reaper source editor with open and save.
- Run action that invokes the installed Reaper CLI and captures stdout/stderr.
- Bounded numeric CSV preview (first two numeric columns).
- Plot view that draws validated series through the portable Plot Engine.
- Status and console area.

The UI uses Win32 controls and GDI; there is no embedded browser. Reaper owns scientific operations. C11 host code owns windowing, process integration, CSV preview and plot viewport geometry.

## Reaper process contract

The desktop host invokes the Reaper command installed on the machine. The default command is py.exe -3 -m reaper --engine treewalk --steps 1000000. Install the Reaper CLI and Python launcher, then open a saved .rpr file and press RUN / F5. The currently documented Reaper reference runtime is a compatibility execution path; this does not imply native AOT parity.

## CSV import v1

The import path is bounded to UTF-8/ASCII-compatible numeric text up to 4 MiB and 100,000 rows. It reads the first two comma- or semicolon-separated numeric columns, skips headers and non-numeric rows, previews up to 24 entries, and creates a line series. Quoted CSV, dates, categories, multiple files, streaming and data joins are not in this increment.

## Plot Engine

plot_engine.h exposes finite-value validation, automatic bounds, degenerate-range expansion, coordinate transforms, hit-testing and nice axis ticks. It does not mutate source arrays. The desktop uses the geometry API to draw a 2D line chart. 3D rendering, linked brushing, scene serialization, zoom/pan and export formats remain follow-on work.

## Build and verification

Configure and run tests on any C11 host:

~~~sh
cmake -S native/studio -B build/studio
cmake --build build/studio --parallel
ctest --test-dir build/studio --output-on-failure
~~~

On Windows, CMake additionally builds the kaskad_studio GUI executable. A successful Windows Scientific Studio workflow uploads the executable as the kaskad-studio-windows-x64 artifact. The CI build is the compiler gate for that target; this session has not run the binary on an interactive Windows desktop.


## Kaskad Studio shell styling

The native Win32 shell uses the shared black, white and yellow workspace hierarchy. The header, command strip and work area occupy separate vertical bands so controls do not overlap the Kaskad product lockup. The command strip uses owner-drawn controls, with RUN receiving the high-emphasis yellow treatment. The sidebar lists the Reaper compute modules (typed arrays, dense and sparse matrices, statistics, adaptive ODE and bounded optimization). The C11 Plot Engine and Win32 renderer remain native; no browser shell is embedded.

The Windows build requires the work-surface brush token C_WORK. Build and verify the executable through the Windows job in .github/workflows/scientific-studio.yml.

## Kaskad Mat Studio — exact K3 workspace

The native Studio includes a dedicated K3 calculation strip backed by the canonical
native radix-1000 library in `native/k3`. It supports exact addition, subtraction,
multiplication and comparison over canonical K3 integer words. Inputs are ASCII-first
(for example `1k`, `1k1` and `50k0k1`); malformed and non-canonical words are
rejected by the native parser.

The portable `kaskad_studio_k3_workspace` adapter is built with the Studio and has
a focused CTest target. On Windows the adapter is linked into the current native
Win32 application, preserving the existing owner-drawn command bar, research
navigator, editor, CSV data preview and plot viewport.

A calculator result is a finite computation, not a mathematical proof, an
independent review or a change to any Kaskad claim status.
