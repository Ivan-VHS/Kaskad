# Kaskad

<p align="center"><strong>Mathematical research corpus and exact reference implementation for the K3 positional system.</strong></p>
<p align="center">[English (US)](README.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md)</p>

<p align="center"><img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research website preview" width="100%"></p>

[CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml) · [CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml) · [Project Atlas](https://cdn.jsdelivr.net/gh/Ivan-VHS/Kaskad@main/PROJECT_ATLAS.html) · [Machine-readable manifest](project-atlas/atlas.json)

## Research overview

Kaskad organizes mathematical research into traceable definitions, assumptions, claims, proof obligations, counterexamples, reproducible computational evidence, and reader-facing publications. The Python package is an exact reference implementation for finite K3 operations. Native C utilities and the static research website are separate implementation and presentation surfaces.

## Repository structure

- Foundations: canonical terminology, assumptions, definitions, and notation.
- K3 system: base-1000 positional notation, canonical syntax, and finite operations.
- Claims and proofs: a claim registry, proof obligations, derivations, and review status.
- Counterexamples: known boundaries, failed cases, and open questions.
- Computational evidence: reproducible finite experiments and implementation traces.
- Publications and website: reader-facing material derived from primary research records.

### The website is not the canonical research record.

The static site is built for navigation and presentation. Definitions, assumptions, proof obligations, counterexamples, and reproducibility procedures remain in the source repository and its canonical documents.

## K3 positional system

The K3 radix is B = 1000 = 10³. A finite value is represented by positional groups with canonical coefficients from 0 through 999; each coefficient is multiplied by its corresponding power of 1000. The separator `k` separates positional groups and is not a multiplication operator. Zeroes required by the canonical representation must be preserved. The Python reference package implements parsing, formatting, normalization, exact integer arithmetic, comparison, and serialization for finite K3 values. The K3-TI finite-measure API uses exact rational arithmetic; continuous integrals and floating-point approximations are outside that exact API.

## Recommended research workflow

Begin with the research index and identify the canonical record for the term or claim under discussion. Read its assumptions and dependencies before quoting a result. When checking a derivation, separate the logical argument from any supporting computation. Reproduce finite experiments using the documented inputs and procedure, then state exactly what those experiments establish. When publishing an explanatory text, link it back to the primary definitions, claim records, and evidence.

## Install the exact Python reference

Requirements: Python 3.11 or newer.

~~~sh
python -m pip install -e .
~~~

~~~python
from kaskad_k3 import add, parse_k3, format_k3

total = add("1k", "1")
value = parse_k3("1k1")

assert total == "1k1"
assert value == 1001
assert format_k3(value) == "1k1"
~~~

## Run the research website

Requirements: Python 3 and a modern browser.

~~~sh
python -m http.server 8080 --directory site
~~~

Open http://127.0.0.1:8080 in a browser.

## Build native utilities

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

The Python reference package and native utilities are independent implementations. A successful native build does not establish the truth of a mathematical claim.

## How to read the evidence

Every research statement should be assigned the right epistemic status. A definition fixes terminology; an assumption states a premise; a theorem requires a valid derivation under its assumptions; a conjecture remains open until proved or refuted; an independent review records an assessment of a specific argument; and a finite computation reports results only for its actual domain. Do not collapse these categories in the README, publications, diagrams, or software output.

The evidence model is deliberately conservative: a computation may confirm a finite case, expose a counterexample, or help detect an implementation defect. It does not replace a proof for an unrestricted statement.

## Scientific integrity and contribution

Preserve primary-source traceability, citations, attribution, and third-party notices. When changing a definition or claim, update its canonical record and any dependent publications. A computational addition should document its input domain, algorithm, exactness guarantees, and limitations. Keep reproducible test data separate from explanatory prose. Do not silently upgrade a hypothesis to a theorem or treat a passing software test as a proof.

Kaskad is a research and software repository, not a claim that every listed statement has been independently proved. Read the canonical record, stated assumptions, and review status before relying on a result.

## Research navigation

[Research index](docs/INDEX.md) · [V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) · [Claim registry](docs/K3_CLAIM_REGISTRY.json) · [Formal epistemic and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) · [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md) · [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) · [Book index](book/README.md)

See [CONTRIBUTING.md](CONTRIBUTING.md) and [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) before changing primary research material. Kaskad is distributed under [Apache-2.0](LICENSE).

---

<p align="center"><sub>Kaskad · K3 positional system · Mathematical research · Four-language documentation</sub></p>
