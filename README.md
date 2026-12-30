# Kaskad: Vyunenko Theory K3 Research Corpus

![Ivan-VHS](assets/ivan-vhs-brand.svg)

> **Product system:** [PRODUCT_SYSTEM.md](PRODUCT_SYSTEM.md)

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


> **Experience system:** [IVHS Design System 2027](https://github.com/Ivan-VHS/Reaper/blob/chore/ivhs-experience-system-2026-12/docs/IVHS_DESIGN_SYSTEM_2027.md) · [Local product profile](docs/IVHS_EXPERIENCE_PROFILE.md)

> Карта проектов: [единый каталог проектов Ivan-VHS](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_INDEX.md).
> **Unified experience:** [IVHS Unified Experience 2027](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVHS_UNIFIED_EXPERIENCE_2027.md)

> **Design convergence:** [IVHS Visual Convergence 2027](https://github.com/Ivan-VHS/Reaper/blob/main/docs/PORTFOLIO_DESIGN_CONVERGENCE_2027.md) · [Product naming](https://github.com/Ivan-VHS/Reaper/blob/main/docs/PRODUCT_NAMING_STANDARD.md)

> **Shared experience system:** [IVHS Modern Editorial 2027](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVHS_MODERN_EDITORIAL_2027.md).

<p align="center">
  <img src="docs/uiux/concept-board.svg" alt="Kaskad mathematical research corpus and K3 positional system" width="800">
</p>

> **Visual concept:** [Open board](docs/uiux/concept-board.svg) · [Refresh specification](docs/uiux/CONCEPT_REFRESH_2026.md) — concept reference, not a live build screenshot.

> **Product system:** [PRODUCT_SYSTEM.md](PRODUCT_SYSTEM.md)

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** This repository is part of an evidence-led engineering portfolio. The shared parent layer unifies contrast and typography while preserving Kaskad's research identity, mathematical notation and scientific data semantics. [Portfolio brand standard](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

The symbol 'k' separates adjacent thousand-based positional groups. It is a group separator, not a multiplication sign.

## Repository contents

- A formal research corpus with definitions, assumptions, claims and proof obligations.
- Exact finite arithmetic and a Python reference implementation.
- Algebraic, number-theoretic, combinatorial, probabilistic and topological extensions.
- Native C11/C++ components and research workbench tools.
- Reproducible computational experiments, tests, examples and citation metadata.

## Evidence and mathematical status

The repository distinguishes definitions, conjectures, proposed statements, proofs, reviewed results and computational evidence. A passing test or finite calculation supports only the tested domain; it does not by itself prove an unrestricted mathematical theorem. Research claims should be evaluated from their stated assumptions and proof material.

## Quick start

Requirements: Python 3.11 or newer.

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## Native components


## Documentation index

- [Canonical K3 syntax](docs/K3_CANONICAL_SYNTAX.md)
- [Structural semantics and ordered sums](docs/K3_STRUCTURAL_SEMANTICS_AND_ORDERED_SUMS.md)
- [Scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [K3 reference vectors](docs/K3_REFERENCE_VECTORS.json)
- [Original cascade formulas](docs/K3_ORIGINAL_CASCADE_FORMULAS.md)
- [Biprime geometry and carry law](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md)
- [Composite radix arithmetic](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)

## Research integrity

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

The earlier C11/Win32 Workbench remains a focused read-only document viewer and function registry browser. Kaskad Studio is the broader multi-repository research and development environment. See [Kaskad Studio — Native Desktop v1](docs/KASKAD_STUDIO_NATIVE_V1.md) for the integration matrix, build profiles and boundaries.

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
- [Documentation control](docs/DOCUMENTATION_CONTROL.md) — mathematical notation, proof status and provenance gates.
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

## CASCADE-H chromatic harmony research extension

Kaskad includes an experimental Reaper source module for perceptual colour geometry, palette generation and weighted harmony scoring.

- [CASCADE-H theory](docs/CHROMATIC_HARMONY_THEORY_V1.md)
- [53-model registry](docs/CHROMATIC_HARMONY_MODELS_V1.json)
- [Reaper engine](reaper/chromatic_harmony.rpr)
- [Reference vectors](tests/vectors/chromatic-harmony-v1.json)

This is an applied research extension and does not alter K3 semantics. Its numeric index is conditional on declared weights, constraints and context; it is not a universal measure of beauty. Reaper runtime conformance and native AOT parity remain explicit follow-up verification gates.

## Shared visual system

This repository follows the [IVHS Triad 22 color system](design-system/IVHS_COLOR_SYSTEM_V1.md). Validate the canonical 22-color token contract with `python design-system/validate_palette.py`.

## Governance: approvals, amounts and language choice

## New contributor resources

- [Getting started](GETTING_STARTED.md) — build, run, and verify the first supported workflow.
- [FAQ](FAQ.md) — answers to common beginner questions and project boundaries.

## Repository engineering completeness

The project-specific 0→100 acceptance map is maintained in [REPOSITORY_ENGINEERING_COMPLETENESS_V1.md](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md). Its machine-readable path and workflow contract is [repository-completeness.v1.json](repository-completeness.v1.json), checked by `python tools/verify_repository_completeness.py`.
