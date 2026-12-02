![Kaskad — mathematical research corpus](assets/kaskad-jade-brand.svg)

# Kaskad

**Mathematics you can trace—from the first definition to the limits of a proof.**

Kaskad is a versioned mathematical research corpus for mathematicians, independent researchers, formal-methods specialists and scientific editors. Definitions, axioms, hypotheses, theorems, proofs, counterexamples and computational evidence are connected through traceable dependencies, while the assumptions and epistemic status of each claim remain explicit.

**The value:** readers can see not only what is claimed, but under which conditions, on what evidence and within which boundaries.

**Signature research cycle:** `Claim → Evidence → Boundaries → Review`

- Trace every claim to its definitions, assumptions, dependencies and source revision.
- Distinguish mathematical proof from conjecture, finite verification, computational observation and numerical estimate.
- Preserve counterexamples and open proof obligations as first-class research outcomes.

[Research map](docs/INDEX.md) · [Claim registry](docs/K3_CLAIM_REGISTRY.json) · [Brand and scientific communication](docs/BRAND_POSITIONING_V1.md)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

## From an idea to mathematical structure

- **The theoretical core.** Canonical definitions, formulas, axiomatic foundations and structural constructions of K3 are organized as a connected mathematical system.
- **V'yunenko Theory.** The central research corpus brings together formulas, domains of applicability, classical correspondences and open questions.
- **Independent research programs.** Gauss Sea develops a separate axiomatics of event space, memory, topology and dynamics; it is not folded into K3.
- **Claim registry.** Definitions, written proofs, open conjectures, counterexamples and applied models have distinct, explicit states.
- **Verification architecture.** Objects, types, dimensions, domains, dependencies, assumptions and counterexamples are treated as part of a mathematical claim—not as footnotes added after the formula.
- **Classical crosswalks.** Dedicated comparisons identify where a construction matches established mathematics, where it is a specialization, and where it introduces a new definition.
- **Computational evidence.** Reference vectors, tests, finite checks and a supporting implementation make specific operations reproducible.
- **Mathematical library.** The editorial layer turns canonical sources into book volumes without creating a competing version of the theory.

## Rigor is part of the design

Kaskad distinguishes a mathematical proof, a written proof draft, independent review, a finite computational experiment and a software test. A passing test is not called a theorem; an open conjecture is not disguised as a result; a counterexample is not removed to make the picture look cleaner. Status belongs to a specific claim and its assumptions.

This discipline makes the corpus useful to theorists, mathematicians, developers, educators and researchers who need to understand exactly what is being asserted—and on what grounds.

## A mathematical model of repository functionality

KASKAD-RFM describes Kaskad through twenty functional coordinates: typed capabilities, dependencies, resource constraints, implementation states and a multidimensional completeness vector. All coordinates are currently PARTIAL; the parametric profile is UNASSESSED. This does not claim unverified functionality.

[Mathematical specification](docs/REPOSITORY_FUNCTIONAL_MATHEMATICS.md) · [Machine-readable model](docs/REPOSITORY_FUNCTIONAL_MODEL.v1.json) · [JSON Schema](schemas/kaskad-repository-functional-model.v1.schema.json)

## Begin the research

Start with the [mathematical materials map](docs/INDEX.md), then explore [V'yunenko Theory](docs/VYUNENKO_THEORY.md), [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md), the [claim registry](docs/K3_CLAIM_REGISTRY.json) and [counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md).

For the independent research program, see [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md). For comparisons with established results, use the [classical mathematics crosswalk](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md). Research procedures and the broader architecture are collected in the [documentation index](docs/README.md).

## Computational reproducibility

The existing `src/kaskad_k3/` package and Python tests are retained legacy/bootstrap reference material. Under the repository agreement, new executable support logic belongs in Reaper or Pytyliki; do not add Python or JavaScript validators, generators, tests, build logic or runtime dependencies. Existing tools may be retired only after a Reaper/Pytyliki replacement demonstrates equivalent validated output and preserves IDs, links, dependencies and provenance. The command below runs the existing compatibility suite only; it is not evidence of migration completion, production parity or mathematical proof.

Run this legacy compatibility suite from the project root:

~~~bash
PYTHONPATH=src python -m unittest discover -s tests -v
~~~

Computational checks support only the cases and domains actually examined. They complement mathematical proof; they do not replace it.

## A research and editorial library

Kaskad brings together registries, dependency graphs, data schemas, research materials and a book-production layer. Canonical mathematics remains in its primary source documents; indexes and editorial editions point back to those sources instead of introducing competing formulations.

- [Complete materials index](docs/INDEX.md)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Formal epistemics and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Reciprocal strengthening program](docs/KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [Mathematical library](book/README.md)
- [Authorship and attribution](docs/ATTRIBUTION_AND_RIGHTS.md)

## The Kaskad principle

Precision in foundations. Coherence in research. Honesty in proof. Reproducibility in computation.

Before proposing changes, read [CONTRIBUTING.md](CONTRIBUTING.md). Authorship, citation and third-party materials are governed by the [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md). The corpus is distributed under the [Apache-2.0 License](LICENSE).

