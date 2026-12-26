# Kaskad

<p align="center"><strong>Mathematical research corpus and K3 positional system.</strong></p>
<p align="center">[English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)</p>

<p align="center"><img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research website preview" width="100%"></p>

## Overview

Kaskad organizes mathematical research into traceable definitions, assumptions, claims, proofs, counterexamples, and reproducible computational evidence. It also develops the K3 positional notation and supporting tools.

## Highlights

- Structured research records with stable identifiers and dependencies.
- Explicit separation of assumptions, claims, proof material, and counterexamples.
- Exact-arithmetic and finite-computation support where applicable.
- Reader-facing research publications and a browsable project site.

## Preview the site

~~~sh
python -m http.server 8080 --directory site
~~~

Then open http://localhost:8080.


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

A computation can check a finite case or support an observation; it does not replace a mathematical proof. Conjectures, estimates, and proven results retain distinct statuses.

**Explore:** [Research corpus](book/) · [Documentation](docs/) · [K3 package](https://pypi.org/project/kaskad-k3/) · [Releases](https://github.com/Ivan-VHS/Kaskad/releases) · [License](LICENSE)
