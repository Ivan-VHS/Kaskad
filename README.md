# Kaskad — mathematical research atlas, K3 positional system and proof evidence

> A versioned mathematical research corpus that connects definitions, claims, proofs, counterexamples and reproducible computational evidence without confusing a test result with a theorem.

[![K3 contract validation](https://github.com/Ivan-VHS/Kaskad/actions/workflows/k3-contract-validation.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/k3-contract-validation.yml)
[![Scientific review gate](https://github.com/Ivan-VHS/Kaskad/actions/workflows/scientific-review-gate.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/scientific-review-gate.yml)

Kaskad is a mathematical research atlas centered on V'yunenko Theory and the K3 positional system. It organizes formal definitions, assumptions, claims, dependencies, proofs, counterexamples and computational results under stable identifiers so that readers can inspect not only a statement, but also the evidence and boundaries behind it.

<p align="center"><img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad mathematical research website captured from the live Chromium-rendered site at 1440 by 1000 pixels" width="100%"></p>

<sub>Live website capture saved in the repository on 2026-12-08. The capture workflow is available at <a href="https://github.com/Ivan-VHS/Kaskad/actions/workflows/readme-screenshots.yml">README screenshot automation</a>.</sub>

<p align="center"><img src="assets/readme/screenshots/research-atlas-overview.svg" alt="Kaskad research atlas vector overview showing mathematical foundations, claim graph and research route" width="100%"></p>

<sub>Research navigation illustration, not a screenshot of the running site and not an additional proof or mathematical claim.</sub>

## Quick Start

**Requirements:** a modern browser for the published site; Python 3 for a local static preview.

~~~sh
python -m http.server 8080 --directory site
~~~

Open http://127.0.0.1:8080. The site is static; mathematical source records and evidence remain in the repository.

Begin research with the [index of research materials](docs/INDEX.md), then read [V'yunenko Theory](docs/VYUNENKO_THEORY.md) and the [canonical K3 syntax](docs/K3_CANONICAL_SYNTAX.md).

## What the corpus contains

- **Definitions and assumptions:** explicit objects, notation, domains and prerequisites.
- **Claim registry:** stable identifiers, claim types, status and dependency links.
- **Proof material:** structured arguments with declared assumptions and open obligations.
- **Counterexamples and boundaries:** cases that limit or refute an unrestricted statement.
- **Computational evidence:** reproducible inputs, reference vectors and finite test results.
- **Independent research tracks:** separate theories remain distinct until a formal mapping is defined.

## K3 in brief

The K3 positional system uses base B = 1000 = 10³. Canonical coefficients range from 0 through 999, and a finite cascade is evaluated as a sum of coefficients multiplied by the corresponding powers of 1000. The separator k separates neighboring positional groups; it is not a multiplication sign.

The zero position is significant. Removing or reordering a zero group may change the represented structure or value. See the [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) for the normative rules.

## How to read evidence

A definition or postulate establishes an object or an assumption. A theorem with a proof establishes a consequence under its stated assumptions. A hypothesis records an open statement. A finite computational test establishes behavior only for the cases that it executes. An independent review records an assessment of a particular proof, not every claim in the corpus.

**Passing software tests is not a mathematical proof.** The presence of a proof draft is not evidence that it has received independent review. The status of each claim belongs to the claim registry and its source document, not to a promotional summary.

## Architecture and reproducibility

~~~text
Definitions / assumptions
          │
          ▼
Versioned claim registry
          │
          ├─ dependency graph
          ├─ proofs and open obligations
          ├─ counterexamples and boundaries
          └─ computational evidence
                 │
                 ▼
         implementation traceability
~~~

Kaskad is a mathematical corpus and research website, not an operating system, general-purpose programming language or standalone IDE. Its tools can support exact computations and finite checks; they do not change the epistemic status of a mathematical statement.

The repository's live screenshot refresh passed on the current documentation branch. Mainline validation is mixed: the scientific review gate passed, while K3 contract validation and integer-multiplicity evidence validation failed in the latest checked mainline run on 2026-12-08. Inspect the badges and their run logs before relying on those claims.

## Research roadmap

- [x] Versioned research atlas and K3 claim registry.
- [x] Static research website and live Chromium screenshot workflow.
- [x] Computational evidence and implementation traceability index.
- [ ] Resolve current K3 contract validation failures.
- [ ] Resolve integer-multiplicity evidence validation failures.
- [ ] Expand independent review and reproducible evidence coverage.

## Explore Kaskad

- [Research index](docs/INDEX.md) · [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) · [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [Proof and epistemic framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Books and distribution](book/README.md) · [Research website source](site/index.html)

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), the [scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) and [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md) before editing mathematical source material. Keep definitions, assumptions, proof status and computational evidence separately traceable.

## License

Kaskad is distributed under [Apache-2.0](LICENSE). Preserve author attribution, bibliography entries and third-party notices.