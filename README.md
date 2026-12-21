# Kaskad

## Language editions

- [English](README.en.md)
- [Українська](README.uk.md)
- [中文](README.zh-CN.md)

**Normative research governance:** [Cascade documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) · [Kaskad Institute Charter](docs/KASKAD_INSTITUTE_CHARTER.md) · [KTM-1 knowledge transition model](docs/MATHEMATICAL_KNOWLEDGE_TRANSITION_MODEL.md)

> **Product system:** [PRODUCT_SYSTEM.md](PRODUCT_SYSTEM.md)
> **Competitive readiness:** [COMPETITIVE_READINESS.md](COMPETITIVE_READINESS.md)

> **Portfolio naming:** [Ivan-VHS Product Naming Standard](https://github.com/Ivan-VHS/Reaper/blob/main/docs/PRODUCT_NAMING_STANDARD.md)

**Главный центр приложения:** [Control Center](control-center/) · [Карта системы](CONTROL_CENTER.md).


![Kaskad — Proof Cartography](docs/uiux/hero.svg)

**Visual atlas:** [Identity Profile](docs/visual-atlas/IDENTITY.md) · [Research Atlas (SVG)](docs/visual-atlas/atlas.svg) · [Tooling Map (SVG)](docs/visual-atlas/TOOLING.svg).


**A mathematical research repository for the K3 positional system and its formal, computational and explanatory records.**

Kaskad keeps mathematical definitions, claims, proof obligations, computational experiments and reader-facing publications in one traceable repository. Its Python package provides an exact reference implementation for finite K3 operations; native C tools and the static research website are separate implementation surfaces.

[![CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml)

## Kaskad Studio — scientific-computing platform

Kaskad is being expanded beyond a mathematical research corpus into **Kaskad Studio**, an integrated environment for numerical computing, data analysis, scientific visualization, simulation, engineering workflows and reproducible research. K3 remains a first-class mathematical subsystem rather than the entire product.

This is an active architecture direction, not a claim that the full MATLAB-class application is already shipped. The current desktop executable remains the read-only Native Research Workbench.

- [Kaskad Studio product layer](platform/README.md)
- [Scientific Studio architecture v1](docs/KASKAD_SCIENTIFIC_STUDIO_ARCHITECTURE_V1.md)
- [Capability and maturity manifest](platform/manifest.v1.json)
- [Typed Array Engine](platform/reaper/typed_array_engine.rpr)
- [Matrix Engine](platform/reaper/matrix_engine.rpr)
- [Numerical Runtime](platform/reaper/numerical_runtime.rpr)
- [Reaper Plot Engine](platform/reaper/plot_engine.rpr)
- [Native Win32 Studio Desktop](native/studio/README.md)
- [Portable Plot Engine tests](native/studio/tests/test_plot_engine.c)
- [Scientific Studio CI](.github/workflows/scientific-studio.yml)
- [Reaper engine smoke program](platform/reaper/scientific_studio_smoke.rpr)
- [Independent numerical reference vectors](platform/tests/scientific_numerics.vectors.json)

## Desktop application

[**Kaskad release workflow**](.github/workflows/release.yml) · [GitHub Releases](https://github.com/Ivan-VHS/Kaskad/releases)

Kaskad Workbench provides exact finite K3 parsing, arithmetic, comparison and positional inspection. The `v*` release workflow runs package tests, builds the standalone desktop application and publishes `Kaskad-Workbench-windows-x64.zip` alongside the Python distributions. As of 2026-12-09, the published Releases page contains only a source-only preview with no attached Workbench or Python distribution assets. Its outputs are calculations, not proofs of conjectures.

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

**Kaskad Studio — native Windows x64 desktop**

The native Studio is implemented in `native/studio` with C++17 and the Win32 API. It brings local Kaskad, Reaper, Pytyliki, DAK, VentuSample, OPlague, Ynifed and MEMENTO checkouts into one research/repository workspace. Source editing is local-first; configure/build/test, companion tools and confirmed local Git branch/commit/fetch/pull/push actions run through each repository's own build system and CLI. The K3 panel separates Kaskad's arbitrary-precision exact reference package from Pytyliki's independent signed-int64 bounded check.

Build from a Windows x64 developer shell with Visual Studio 2022 and CMake:

~~~powershell
cmake -S . -B build/studio -A x64
cmake --build build/studio --config Release --target kaskad_studio
ctest --test-dir build/studio/native/studio -C Release --output-on-failure
~~~

The executable is generated at `build/studio/native/studio/Release/kaskad_studio.exe`. Release packaging is kept separate from this source-build milestone until the Windows runtime acceptance and release workflow are complete.

The previous `desktop/kaskad_desktop.py` file is a legacy Python/Tkinter K3 prototype; it is not Kaskad Studio and is not used by the native Studio executable.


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

The root CMake project contains native C11 research-search/function-access targets and a C++17 Studio core (plus the Win32 Studio application on Windows):

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

The Python reference package and native utilities are independent implementations. A successful native build does not establish the truth of a mathematical claim. Kaskad Studio exposes two explicitly separate K3 arithmetic engines: the arbitrary-precision `kaskad_k3` reference package and Pytyliki's independent signed-int64 bounded C11 cross-check.

### Native research workbench

The C11/Win32 desktop target provides a three-zone research workspace over canonical local documents and the existing native function registry. The central editor is writable, and **SAVE DRAFT** persists an editable user-owned copy through a separate save dialog; the opened source is protected from overwrite. Native search operates on the saved source/draft selected in the workspace. This target does not add a proof engine, recursively index the corpus, or replace the static research site.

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

- [CASCADE-H color harmony theory](docs/COLOR_HARMONY_THEORY_V1.md) — Reaper implementation of 53 color models, four geometric pillars, palette geometry and evidence limits.

- [Documentation index](docs/README.md) — mathematical topics, research evidence and implementation references.
- [Documentation control](docs/DOCUMENTATION_CONTROL.md)
- [Unified documentation standard](docs/UNIFIED_DOCUMENTATION_STANDARD.md) — mathematical notation, proof status and provenance gates.
- [Compression and integrity standard](docs/DOCUMENTATION_COMPRESSION_STANDARD.md) — lossless documentation maintenance without removing proof obligations.
- [Research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md) — current synthesis and status boundaries.
- [K3 reference vectors](docs/K3_REFERENCE_VECTORS.json) — finite, explicitly scoped executable examples.
- [K3 original cascade formulas](docs/K3_ORIGINAL_CASCADE_FORMULAS.md) — source derivations and formula provenance.
- [K3 biprime geometry and carry law](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md) — radix factorization and carry analysis.
- [K3 composite-radix arithmetic](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md) — exact arithmetic contract.
- [English edition](README.en.md) · [Українська редакція](README.uk.md) · [中文版本](README.zh-CN.md).
- [Kaskad Institute Charter](docs/KASKAD_INSTITUTE_CHARTER.md) — research governance and evidential boundaries.
- [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Book index](book/README.md)
## Language editions and research governance

- [English edition](README.en.md)
- [Українська редакція](README.uk.md)
- [中文版本](README.zh-CN.md)
- [Scientific documentation standard — Cascade Edition 1.0.0](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Kaskad Institute Charter](docs/KASKAD_INSTITUTE_CHARTER.md)
- [KTM-1 research knowledge-transition model](docs/MATHEMATICAL_KNOWLEDGE_TRANSITION_MODEL.md)


Preserve author attribution, source citations and third-party notices. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary research material. Kaskad is distributed under [Apache-2.0](LICENSE).

## Commercial 66 visual system

This repository uses the shared [COMMERCIAL 66 palette](design-system/COMMERCIAL_66_COLOR_SYSTEM_V1.md) with [machine-readable tokens](design-system/commercial-66.json). Visual balance target: **60% neutral surfaces / 25% structural contrast / 10% primary accent / 5% supporting and status accents**. Kaskad identity accent: **Natural Green** (`#5E9C6A`). Mathematical plots, symbolic annotations and proof/status semantics retain their domain colors.
## New contributor resources

- [Getting started](GETTING_STARTED.md) — build, run, and verify the first supported workflow.
- [FAQ](FAQ.md) — answers to common beginner questions and project boundaries.

## Ecosystem boundary

See [ECOSYSTEM_BOUNDARIES.md](ECOSYSTEM_BOUNDARIES.md) for this repository's domain ownership, permitted integrations, and cross-project change gates.

## Chirva Framework

[Chirva v1](docs/CHIRVA_FRAMEWORK_V1.md) and its `kaskad_chirva` package provide deterministic, bounded layered-structure generation, graph validation and structural metrics. It is separate from the canonical K3 arithmetic package.
