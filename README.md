# Kaskad: Vyunenko Theory K3 Research Corpus

<!-- README_LANGUAGE_SWITCHER -->
**Read this in:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->

![Kaskad — project visual preview](docs/uiux/hero.svg)
## Repository map

> **Project Atlas:** [Interactive module explorer](PROJECT_ATLAS.html) · [Architecture map](PROJECT_ATLAS.md) · [Control Center](control-center/index.html)


<p align="center"><strong>Mathematical research corpus and K3 positional system.</strong></p>
<p align="center">[English](README.en.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)</p>

> **Design system:** [Shared IVHS design system](design-system/README.md) · [Color](design-system/IVHS_COLOR_SYSTEM_V1.md) · [Typography](design-system/TYPOGRAPHY_SYSTEM_V1.md)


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

## Research corpus

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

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

## Documentation and citations

## How to interpret evidence

| Record type | What it establishes |
|---|---|
| Definition | Meaning of a mathematical object or term |
| Postulate / assumption | A declared premise used by an argument |
| Theorem with proof | A consequence derived under stated assumptions |
| Hypothesis / conjecture | An open statement requiring proof or counterexample |
| Independent review | An assessment of a particular argument or claim |
| Finite computational test | Behavior for the cases actually executed |

A passing software test is not a mathematical proof. A proof draft is not automatically independently reviewed. A finite computation can support or challenge a statement, but its scope is limited to its inputs and procedure. Read each claim's canonical record rather than inferring its status from a summary or diagram.

## Research documentation

- [Full research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 composite radix arithmetic](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [K3 reference vectors](docs/K3_REFERENCE_VECTORS.json)
- [K3 original cascade formulas](docs/K3_ORIGINAL_CASCADE_FORMULAS.md)
- [Cascade exponent-to-digit classification](docs/CASCADE_EXPONENT_DIGIT_CLASSIFICATION.md) — general-base proof, decimal classification, K3 base-1000 coefficient set, modular cross-checks, cardinality and syntax/value semantics.
- [K3 biprime geometry and carry law](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md)
- [K3 composite radix arithmetic](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Books and distribution](book/README.md)

## Contributing and license

## Shared visual system

The deployed research website loads the portfolio-wide black / chalk / signal-yellow presentation adapter after its existing identity layer. See [Kaskad visual system 2027](docs/uiux/KASKAD_VISUAL_SYSTEM_2027.md) for the covered site surfaces and semantic boundaries.

This repository follows the [IVHS Triad 22 color system](design-system/IVHS_COLOR_SYSTEM_V1.md). Validate the canonical 22-color token contract with `python design-system/validate_palette.py`.


## New contributor resources

- [Getting started](GETTING_STARTED.md) — build, run, and verify the first supported workflow.
- [FAQ](FAQ.md) — answers to common beginner questions and project boundaries.


## Ivan-VHS brand standard

Kaskad follows the shared Ivan-VHS portfolio identity. The canonical project lockup is [`docs/uiux/hero.svg`](docs/uiux/hero.svg); research notation, claims, evidence and mathematical content remain repository-specific.

## Polyglot Native

Optional native interop module: [ABI, build instructions and project-specific boundaries](modules/polyglot-native/README.md) · [C ABI header](modules/polyglot-native/include/ivhs_polyglot.h) · [smoke test](modules/polyglot-native/tests/polyglot_smoke.c).
