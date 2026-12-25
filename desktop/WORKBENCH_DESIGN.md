# Kaskad Workbench — Worksheet and Matrix Lab v0.3

**Publisher:** Ivan-VHS
**Product:** Kaskad Workbench Studio
**Scope:** a bounded mathematical workbench for the K3 positional system, integrated into the existing native research Studio.

## Interface

The existing DPI-aware three-pane Studio remains the application shell: K3 operation inputs on the left, a central notebook and the existing variable/history inspector on the right. The center contains Overview, Worksheet, Matrix Lab, Plot Studio and Research tabs. Existing Noir / Chalk / Signal Yellow tokens and the Chronos adapter remain authoritative.

## Features

### Worksheet
- Bounded 20-row × 12-column (A–L) K3 worksheet with direct cell editing, formula bar, recalculation, new/open/save and CSV import/export.
- Versioned .kwsheet.json stores source cell inputs; writes use a temporary file followed by atomic replacement.
- Closed formulas: =A1, =A1+B1, =A1-B1, =A1*B1, =SUM(A1:B4), =PRODUCT(A1:B4).
- Blank cells evaluate as K3 zero. Circular references fail closed. No eval, macros or arbitrary script execution.
- Cell/formula length capped at 128 characters; sheets limited to 240 cells and 4 MiB. CSV import is limited to 4 MiB.

### Matrix Lab
- Rectangular matrices up to 8 × 8 with canonical K3 integer entries.
- Exact addition, multiplication and transpose; determinants by cofactor expansion for square matrices up to 5 × 5.
- Shape mismatches and oversized inputs return explicit errors.

### Plot Studio
- Line plots from matching sequences of 2–2,000 canonical K3 integer values.
- Source coordinates remain exact; only screen-pixel positions are projected for display.
- A finite plot is not a continuous model, fit, interpolation or proof.

### Research
- Read-only navigation into bundled K3 syntax, reference vectors, proof framework and development-status documents.
- The repository remains the canonical source.

## Mathematical and safety invariants
1. Numeric words are parsed and formatted through the canonical kaskad_k3 API.
2. Formula parsing is closed and bounded; no arbitrary source is executed.
3. A finite computation, software test or chart is not a mathematical proof.
4. Definitions, axioms, proofs, citations and claim identifiers are unchanged by desktop UI work.

## Non-goals for v0.3

No claim of full MATLAB or Excel parity; no arbitrary scripting, symbolic algebra, calculus, PDE solvers, GPU arrays, 3D graphics, XLSX/ODS compatibility, pivot tables, macros, external data connections or collaborative editing.

## Windows distribution

The Windows workflow bundles offline research documents, builds the existing desktop entry point with PyInstaller, compiles a per-user Inno Setup installer, smoke-tests silent install/launch/uninstall, calculates SHA-256 and attests the package. Only the matching Actions run can establish a completed binary build.