# Kaskad

**Mathematics you can trace—from the first definition to the limits of a proof.**

Kaskad is a mathematical research environment where theories, definitions, conjectures, proofs, counterexamples and computational evidence form one connected, inspectable body of work. It is more than a showcase of formulas: it is an architecture for mathematical knowledge, where every object has context, every claim carries assumptions and a status, and every dependency has a traceable reason.

The corpus is centered on the V'yunenko Theory and the K3 system, alongside independent mathematical programs, formal research tools, claim registries and an editorial library.

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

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

## Begin the research

Start with the [mathematical materials map](docs/INDEX.md), then explore [V'yunenko Theory](docs/VYUNENKO_THEORY.md), [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md), the [claim registry](docs/K3_CLAIM_REGISTRY.json) and [counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md).

For the independent research program, see [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md). For comparisons with established results, use the [classical mathematics crosswalk](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md). Research procedures and the broader architecture are collected in the [documentation index](docs/README.md).

## Computational reproducibility

The legacy reference package, historical tests and reference vectors support bounded checks of specific operations. The previous Python test command is intentionally not documented as a supported workflow. A native Reaper/Pytyliki verification path remains part of the unfinished migration; no native test command is claimed until semantic, evidence and CI parity has been demonstrated.

Computational checks support only the cases and domains actually examined. They complement mathematical proof; they do not replace it.

## A research and editorial library

Kaskad brings together registries, dependency graphs, data schemas, research materials and a book-production layer. Canonical mathematics remains in its primary source documents; indexes and editorial editions point back to those sources instead of introducing competing formulations.

- [Complete materials index](docs/INDEX.md)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Formal epistemics and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Reciprocal strengthening program](docs/KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [Mathematical library](book/README.md)
- [Authorship and attribution](docs/ATTRIBUTION_AND_RIGHTS.md)

## Project scope and native implementation

Kaskad is a mathematical research repository—not an operating system, programming language, IDE, application or general-purpose software product. References to DAK, Reaper, Pytyliki, OPlague and VentuSample describe explicitly scoped mathematical correspondences only; they do not imply shared code or product integration.

Kaskad-owned implementation logic is restricted to **Reaper** and **Pytyliki**. Reaper owns canonical mathematical semantics; Pytyliki supports native verification and systems tooling. Python, JavaScript and TypeScript are not permitted for Kaskad-owned source, tests, generators, validators, build logic or mandatory tools.

**Migration is not complete.** The recorded baseline inventory lists 27 legacy source files (12 Python and 15 JavaScript), plus dependent runtime and CI wiring. Legacy files must not be described as migrated or removed until semantic and evidence parity, independent verification, CI migration and clean-checkout reproducibility are proven.

See the [project contract](project-contract.json), [mathematics quality contract](quality-mathematics.json), [computation quality contract](quality-computation.json), [native language policy](docs/NATIVE_LANGUAGE_POLICY.md), [development status](docs/DEVELOPMENT_STATUS.md) and [repository architecture](docs/REPOSITORY_ARCHITECTURE.md).

## Current evidence snapshot

The K3 registry contains **113 claims** and its dependency graph contains **113 nodes and 140 directed edges**. These counts do not represent the number of proved theorems. The registry does not currently record independent mathematical review for its proof claims.

As of 2 December 2026, the latest observed **main** revision was **5f0c515cfd611eceec9f3250076e3605430894c9**. GitHub returned no combined status checks for that commit, so CI for that revision is **not verified**. An empty status list is neither a pass nor a failure.

## The Kaskad principle

Precision in foundations. Coherence in research. Honesty in proof. Reproducibility in computation.

Before proposing changes, read [CONTRIBUTING.md](CONTRIBUTING.md). Authorship, citation and third-party materials are governed by the [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md). The corpus is distributed under the [Apache-2.0 License](LICENSE).
