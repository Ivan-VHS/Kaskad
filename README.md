# Kaskad

> **Product system:** [PRODUCT_SYSTEM.md](PRODUCT_SYSTEM.md)

**Главный центр приложения:** [Control Center](control-center/) · [Карта системы](CONTROL_CENTER.md).


![Kaskad unified UI/UX hero](docs/uiux/hero.svg)

**Unified UI/UX 2026:** shared components, accessibility and motion contract; [50-pattern product UX specification](docs/UTKA_UNIFIED_UI_UX_2026.md) (design inventory, not an implementation-status claim).


**A mathematical research repository for the K3 positional system and its formal, computational and explanatory records.**

Kaskad keeps mathematical definitions, claims, proof obligations, computational experiments and reader-facing publications in one traceable repository. Its Python package provides an exact reference implementation for finite K3 operations; native C tools and the static research website are separate implementation surfaces.

[![CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml)

## Desktop applications

### Kaskad Studio — native repository environment

Kaskad Studio is the native Windows x64 desktop workspace for the complete local Kaskad checkout: repository navigation and editing, multi-file C11 search, native function registry, Git workflow, CMake/CTest, and explicit Reaper/Pytyliki peer tools.

The Windows CI workflow builds kaskad_studio.exe, packages it as Kaskad-Studio-windows-x64.zip, and retains the artifact for 30 days:

[**Open Kaskad Studio Windows x64 build artifacts**](https://github.com/Ivan-VHS/Kaskad/actions/workflows/kaskad-studio-native.yml)

Build from source:

~~~powershell
cmake -S . -B build/native -A x64
cmake --build build/native --config Release --parallel 2
ctest --test-dir build/native -C Release --output-on-failure
cmake --install build/native --config Release --prefix dist/kaskad-studio
~~~

The installed executable is dist/kaskad-studio/kaskad_studio.exe. See [Kaskad Studio native architecture](docs/KASKAD_STUDIO_NATIVE.md) for the implemented features, peer-service contracts and limits.

### Kaskad Workbench — finite K3 calculator

[**Download Kaskad Workbench — Windows x64**](https://github.com/Ivan-VHS/Kaskad/releases)

Workbench is the separate finite K3 calculation and positional-inspection utility. Its outputs are calculations, not proofs of conjectures. It is not the full-repository Studio environment.

The legacy Python desktop preview can still be started from source with python desktop/kaskad_desktop.py; it is not the native Kaskad Studio target.


## Research structure

| Layer | Contents |
|---|---|
| Foundations and definitions | Canonical terminology, assumptions and mathematical objects |
| K3 system | Base-1000 positional notation, syntax and finite operations |
| Claims and proofs | Claim registry, proof obligations, derivations and review status |
| Counterexamples | Known boundaries, failed cases and open questions |
| Computational evidence | Reproducible finite experiments and implementation traces |
| Publications | Reader-facing research texts derived from primary records |
| Research website | Static navigation and presentation layer |

The website is not the source of mathematical truth. Definitions, claims, assumptions, proof records and computational procedures in the repository remain canonical.

## K3 positional system

The K3 radix is B = 1000 = 10^3.

A finite K3 integer is represented by positional groups with canonical coefficients from 0 through 999. The value is the sum of each coefficient multiplied by its corresponding power of 1000. The separator k separates positional groups; it is not a multiplication operator. Zeroes required by canonical positional representation must be preserved.

The Python reference package implements parsing, formatting, normalization, exact integer arithmetic, comparison and serialization for finite K3 values. The K3-TI finite-measure API uses exact rational arithmetic. Continuous integrals and floating-point approximations are outside that exact API.

## Install the Python reference package

**Requirements:** Python 3.11 or newer.

~~~sh
python -m pip install -e .
~~~

Example:

~~~python
from kaskad_k3 import add, parse_k3, format_k3

total = add("1k", "1")
value = parse_k3("1k1")

assert total == "1k1"
assert value == 1001
assert format_k3(value) == "1k1"
~~~

## Open the research website

**Requirements:** Python 3 and a modern browser.

~~~sh
python -m http.server 8080 --directory site
~~~

Open [http://127.0.0.1:8080](http://127.0.0.1:8080). The static site is a presentation layer. Its diagrams and summaries are not mathematical proofs.

## Build native utilities

The root CMake project contains native research-search and function-access targets:

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

The Python reference package and native utilities are independent implementations. A successful native build does not establish the truth of a mathematical claim.

### Native Windows research workbench

The C11/Win32 desktop target provides a read-only three-zone research workspace over canonical local documents and the existing native function registry. It reuses the explicit-file C search action; it does not add a proof engine, recursively index the corpus, or replace the static research site.

~~~powershell
cmake -S . -B build/native -A x64
cmake --build build/native --config Release --target kaskad_research_workbench
ctest --test-dir build/native/native/research_workbench -C Release --output-on-failure
~~~

See [Native Research Workbench](docs/KASKAD_NATIVE_WORKBENCH.md) for its supported operations and boundaries. The executable is emitted under `build/native/native/research_workbench/Release/` with Visual Studio generators.

## How to read research evidence

| Record | Meaning |
|---|---|
| Definition | Declares the meaning of an object or term |
| Assumption / postulate | States a premise used by an argument |
| Theorem with proof | Gives a derivation under stated assumptions |
| Hypothesis / conjecture | An open statement requiring proof or counterexample |
| Independent review | An assessment of a specific argument or claim |
| Finite computation | Evidence limited to the inputs and procedure actually run |

A passing software test is not a mathematical proof. A draft proof is not independently reviewed merely because it is written down. Read the canonical record and its stated assumptions before relying on a claim.

## Research navigation

- [Documentation index](docs/README.md) — mathematical topics, research evidence and implementation references.
- [Documentation control](docs/DOCUMENTATION_CONTROL.md)
- [Unified documentation standard](docs/UNIFIED_DOCUMENTATION_STANDARD.md) — mathematical notation, proof status and provenance gates.
- [Compression and integrity standard](docs/DOCUMENTATION_COMPRESSION_STANDARD.md) — lossless documentation maintenance without removing proof obligations.
- [Research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Book index](book/README.md)

Preserve author attribution, source citations and third-party notices. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary research material. Kaskad is distributed under [Apache-2.0](LICENSE).

## Shared visual system

This repository follows the [IVHS Triad 22 color system](design-system/IVHS_COLOR_SYSTEM_V1.md). Validate the canonical 22-color token contract with `python design-system/validate_palette.py`.


## New contributor resources

- [Getting started](GETTING_STARTED.md) — build, run, and verify the first supported workflow.
- [FAQ](FAQ.md) — answers to common beginner questions and project boundaries.
