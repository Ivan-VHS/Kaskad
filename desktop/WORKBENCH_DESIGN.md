# Kaskad Workbench — Sheet and Matrix Surface v0.3.0

**Publisher:** Ivan-VHS  
**Product:** Kaskad Workbench  
**Scope:** a bounded mathematical workbench for the K3 positional system, not a general-purpose spreadsheet, programming environment or replacement for a computer-algebra system.

## Product surface

The desktop shell follows the supplied three-zone layout: a left project/workspace rail, a central working surface and a right inspector. Five primary workspaces are available: K3 Calculator, Spreadsheet, Matrix Lab, Plot Studio and Research Library. The visual system is a high-contrast graphite interface with restrained pale-gold emphasis; text, boundaries, selected cells and controls remain legible without neon effects or decorative noise.

### K3 Calculator

- Exact addition, subtraction, multiplication and comparison through the existing `kaskad_k3` reference API.
- Canonical K3 parsing/formatting, positional depth, coefficient groups, divisibility valuation and a parse/format round-trip indicator.
- Inputs are bounded to 120 characters each.
- A calculation receipt records the expression, canonical result and finite-computation boundary. It never changes a claim's epistemic status.

### Spreadsheet

- A bounded 20-row × 12-column (A–L) K3 worksheet.
- Direct cell editing, formula bar, recalculation, new/open/save, and CSV import/export.
- The versioned `.kwsheet.json` format stores only the schema version and cell inputs. The file is written atomically through a temporary file and rename.
- Supported formulas: `=A1`, `=A1+B1`, `=A1-B1`, `=A1*B1`, `=SUM(A1:B4)` and `=PRODUCT(A1:B4)`.
- Empty cells evaluate as K3 zero for formula ranges. Formula references are bounded to the active sheet; circular references produce a visible cell error.
- Formula length is capped at 128 characters. The implementation uses a closed parser and the canonical K3 API; it does not use `eval`, arbitrary Python, macros or floating-point coercion.
- CSV input is capped at 4 MiB and the worksheet's row/column bounds. CSV values are interpreted as K3 words or supported formula inputs, not Excel-style locale-dependent decimals.

### Matrix Lab

- Rectangular input matrices up to 8 × 8 with canonical K3 integer entries.
- Exact matrix addition, matrix multiplication and transpose.
- Exact determinant by finite cofactor expansion for square matrices up to 5 × 5. Larger determinant calculations are rejected rather than silently becoming expensive.
- Shape mismatches, non-canonical words and oversized input return explicit errors.

### Plot Studio

- Line plots from two matching sequences of 2–2,000 canonical K3 integer values.
- Source values and ranges remain integers; only screen-pixel coordinates are projected for display.
- The plot is a visual aid, not a continuous model, a fit, an interpolation or proof of a mathematical proposition.

### Research Library

- Read-only navigation into the bundled canonical index, K3 syntax, proof framework and reference vectors.
- The installer includes the selected documentation tree so the reader remains useful offline.
- Research source remains canonical in the Kaskad repository. The viewer is a projection and cannot rewrite claims or proofs.

## Data and safety invariants

1. K3 integers remain exact; decimal floating-point values are not accepted by the calculator, sheet or matrix entry points.
2. The UI delegates canonical K3 arithmetic to `src/kaskad_k3`; it does not create an alternate radix implementation.
3. Worksheet formulas use a closed grammar and bounded references; no arbitrary source execution is exposed.
4. Worksheet writes are atomic. Workbook opening validates schema, cell references, value types and cell-count limits.
5. Matrix and plot inputs are bounded before processing.
6. A finite computation, successful software test, chart or receipt is not a mathematical proof and does not update claim status.
7. Proofs, definitions, axioms, citations and claim identifiers remain unchanged by desktop engineering work.

## Deliberate non-goals for v0.3.0

This increment does not claim parity with MATLAB or Excel. It does not include arbitrary programming scripts, symbolic algebra, calculus, numerical solvers, GPU arrays, 3D graphics, XLSX/ODS compatibility, pivot tables, macros, VBA, external data connections, collaborative editing or unbounded matrices. These features require separately reviewed domain contracts and reproducible computational evidence.

## Windows distribution

The Windows workflow compiles the Tk host as a standalone `Kaskad-Workbench.exe` with PyInstaller, bundles the selected offline research documents, creates an Inno Setup installer, runs a silent install/launch/uninstall smoke test, and uploads checksummed release assets. The executable and installer are Windows x64 artifacts. Their actual build and smoke-test status is established only by the matching GitHub Actions run; a source commit alone is not evidence of a completed binary build.