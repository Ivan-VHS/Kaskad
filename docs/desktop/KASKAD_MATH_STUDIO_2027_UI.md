# Kaskad Math Studio 2027 — native UI direction

## Product scope

This is a visual refresh of the existing native Win32 scientific workspace. It does not turn Kaskad into an OS, general-purpose IDE or runtime. Kaskad remains mathematics-first and documentation-first.

## Existing capabilities retained

- Open and save bounded UTF-8 Reaper source files.
- Run the current `.rpr` source through the installed Reaper CLI using the existing F5 / Run command.
- Import CSV for the first two numeric columns.
- Inspect data, render plots through the existing Plot Engine, load the existing demo plot, and inspect plot points.
- Read process output and exit status in the existing console.

No new calculation, theorem status, data mutation or host capability is introduced by this visual layer.

## 2027 visual direction

- Matte black application canvas and header.
- Graphite panels, restrained borders and bright paper-white text.
- Solar-yellow primary action and plot line; neutral gray secondary information.
- Distinct title and command rows, stable project navigation, proportional editor / plot panels, and lower data / output panels.
- Owner-drawn controls provide consistent focus, pressed and disabled states without introducing another GUI dependency.

## Epistemic boundary

A plotted series, numerical output or finite check is a computational observation. It is not a formal proof and must not change the status of a claim or theorem.
