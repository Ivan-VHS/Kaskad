# Kaskad: Vyunenko Theory K3 Research Corpus

> **Product system:** [PRODUCT_SYSTEM.md](PRODUCT_SYSTEM.md)
> **Competitive readiness:** [COMPETITIVE_READINESS.md](COMPETITIVE_READINESS.md)

**Главный центр приложения:** [Control Center](control-center/) · [Карта системы](CONTROL_CENTER.md).


<p align="center"><strong>Mathematical research corpus and K3 positional system.</strong></p>
<p align="center">[English](README.en.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)</p>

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

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

**Explore:** [Research corpus](book/) · [Documentation](docs/) · [K3 package](https://pypi.org/project/kaskad-k3/) · [Releases](https://github.com/Ivan-VHS/Kaskad/releases) · [License](LICENSE)
## Repository Atlas

A generated map of the product surfaces, module roots, architecture registries, entry points, tests and CI delivery paths.

Run `python tools/repository_atlas.py` to create `ATLAS.html` (interactive dashboard) and `ATLAS.md` (GitHub-renderable map). Run `python tools/repository_atlas.py --check` to validate discovered architecture JSON files.

The **Repository Atlas** GitHub Actions workflow publishes both reports as a downloadable artifact on pushes to `main`; it can also be started manually from Actions.

## Visual help and quick reference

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
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md) — consolidated definitions, dependencies and evidence boundaries.
- [K3 reference vectors](docs/K3_REFERENCE_VECTORS.json) — finite, reproducible notation and arithmetic fixtures.
- [Original cascade formulas](docs/K3_ORIGINAL_CASCADE_FORMULAS.md) — source formulas with stated interpretation boundaries.
- [Biprime geometry and carry law](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md) — factorization and carry-related derivations.
- [Composite-radix arithmetic](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md) — exact arithmetic and CRT structure for radix 1000.
- [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Book index](book/README.md)

Preserve author attribution, source citations and third-party notices. Read [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary research material. Kaskad is distributed under [Apache-2.0](LICENSE).

Read [CONTRIBUTING.md](CONTRIBUTING.md), the [scientific mathematical documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) and [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary mathematical material. Kaskad is distributed under [Apache-2.0](LICENSE). Preserve author attribution, citations and third-party notices.


## Native K3 parser (C11 + Swift 6)

[`native-k3/`](native-k3/README.md) provides a bounded native parser for base-1000 K3 words, with separate strict-canonical and K3-PAD import modes, preserved source widths and checked UInt64 evaluation. It validates syntax and finite numeric cases; it does not claim to prove corpus theorems. Run `swift test --package-path native-k3`.
