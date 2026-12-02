<div align="center">
  <img src="assets/kaskad-jade-atlas.svg" alt="Kaskad jade mathematical atlas" width="100%" />
  <p><strong>MATHEMATICS · DEFINITIONS · PROOFS</strong></p>
  <p><sub>V'YUNENKO THEORY · RESEARCH PROGRAMS · TRACEABLE EVIDENCE</sub></p>
</div>

<p align="center">
  <a href="docs/INDEX.md">RESEARCH MAP</a> ·
  <a href="docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md">MATHEMATICAL ARCHITECTURE</a> ·
  <a href="site/index.html">WEB ATLAS</a> ·
  <a href="docs/VYUNENKO_THEORY.md">V'YUNENKO THEORY</a> ·
  <a href="docs/K3_CANONICAL_SYNTAX.md">K3 SYNTAX</a>
</p>

# Kaskad

**Mathematics you can trace—from a definition to the limits of a proof.**

Kaskad is a versioned mathematical research corpus. It connects definitions, formulas, axioms, conjectures, proofs, counterexamples and computational evidence while preserving each claim's assumptions, dependencies, provenance and status.

**For:** mathematicians, independent researchers, formal-methods specialists and computational scientists.

**Research loop:** Define → Justify → Check → Record

[Research map](docs/INDEX.md) · [V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 canon](docs/K3_CANONICAL_SYNTAX.md) · [Claim registry](docs/K3_CLAIM_REGISTRY.json) · [Development status](docs/DEVELOPMENT_STATUS.md)

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

## Central mathematical source

**V'yunenko Theory** is the central mathematical subject of Kaskad. Start with the [canonical treatise](docs/VYUNENKO_THEORY.md), then consult the [mathematical system architecture](docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md), the [academic architecture and source-of-truth map](docs/THEORY_ARCHITECTURE.md), the [canonical syntax](docs/K3_CANONICAL_SYNTAX.md), and the [claim registry](docs/K3_CLAIM_REGISTRY.json).

The K3 core, compatible extensions, independent research programs, applied models, and computational evidence are distinct classes of material. A test or CI run supports only the checks executed on a specific revision; it does not prove a mathematical theorem.

---

## What Kaskad contains

- **V'yunenko Theory.** Definitions, formulas, applicability domains, classical correspondences and open questions.
- **The canonical K3 core.** A radix-1000 positional system with canonical coefficients, strict syntax and exact integer semantics.
- **Independent research programs.** Each direction retains its own objects, assumptions and proof obligations. Similarity does not merge distinct axiom systems.
- **Registries and graphs.** Claims, proofs, counterexamples and dependencies have identifiers and traceable relationships.
- **Classical crosswalks.** Dedicated documents distinguish an established correspondence from a specialization, a new definition or an analogy that remains unproved.
- **Computational evidence.** Reference vectors, finite checks and reproducible experiments support only the explicitly examined scope.
- **Mathematical library.** Editorial editions point to canonical sources and do not create a parallel version of the theory.

## The canonical K3 core

The radix and coefficient domain are:

$$
B = 1000,\qquad D_B=\{0,1,\ldots,999\}.
$$

For a finite coefficient profile \(a=(a_0,\ldots,a_m)\):

$$
\text{Val}_{K3}(a)=\sum_{i=0}^{m}a_iB^i,
\qquad a_i\in D_B.
$$

**In words:** the value of a profile is the sum of each coefficient multiplied by one thousand raised to its position.

| Symbol | Canonical meaning |
|---|---|
| B | Numeric radix, equal to 1000 |
| k | Lexical separator between adjacent groups; not a radix or multiplier |
| S_B | Separately defined positional-shift operator |
| a_i | Coefficient at position i, from 0 through 999 |

For example, 50k0k has profile (0, 0, 50) and value 50 × 1000² = 50,000,000. The symbol k only separates groups. The strict grammar and writing modes are defined in [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md).

## Claim status: proof is not a test

Kaskad has no single global status such as “the theory is proven” or “the corpus is verified.” Status belongs to an individual claim, its assumptions, dependencies and source revision.

| Evidence type | What it establishes |
|---|---|
| Definition / axiom | Introduction of an object or a starting proposition—not a theorem |
| Conjecture | An open claim requiring proof or a counterexample |
| Theorem / lemma / corollary | A result with explicit conditions and a proof |
| Counterexample | An admissible object refuting a precisely identified claim |
| Finite exhaustive check | A check of the entire explicitly specified finite domain |
| Computational observation | A result tied to a procedure, data set and revision |
| Implementation status | The state of a software tool, not mathematical truth |

**A test is not a proof. CI confirms only checks actually run on a specific commit.** Finite enumeration supports a finite-domain claim only when the domain is fully exhausted and the checked predicate exactly matches the claim.

Mathematical, computational, engineering and external scientific status are tracked separately. Repository content does not imply independent peer review or scientific recognition.

## Where to start

| Goal | Source |
|---|---|
| Understand the corpus | [Research map](docs/INDEX.md) · [Documentation index](docs/README.md) |
| Study the main theory | [V'yunenko Theory](docs/VYUNENKO_THEORY.md) |
| Study K3 | [Canonical syntax](docs/K3_CANONICAL_SYNTAX.md) · [Mathematical-computational core](docs/KASKAD_MATHEMATICAL_COMPUTATIONAL_CORE.md) |
| Check claims | [Claim registry](docs/K3_CLAIM_REGISTRY.json) · [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) |
| Study methodology | [Formal epistemics](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| Review the target mathematical-language workbench architecture | [Mathematical language profile and Kaskad Studio](docs/KASKAD_MATHEMATICAL_LANGUAGE_AND_WORKBENCH.md) |
| Check implementation | [Development status](docs/DEVELOPMENT_STATUS.md) |

The [Kaskad web atlas](site/index.html) provides visual navigation. Canonical definitions, proofs and claim statuses remain in the source documents and registries.

## Computational reproducibility

The repository retains reference vectors, schemas, tests and legacy/bootstrap tools. They help reproduce specific computational checks; they do not define the theory and do not replace a proof. The existing reference test suite can be run with:

- [Vyunenko Theory of K3 — foundational specification](docs/VYUNENKO_THEORY.md)
- [Chumny Verdict Theory — CV-1](docs/CHUMNY_VERDICT_THEORY.md)
- [Cascade balance, normalization, and invariants](docs/CHAPTER_II_CASCADE_BALANCE.md)
- [Canonical K3 syntax and formal grammar](docs/K3_CANONICAL_SYNTAX.md)
- [Canonical foundations, algebra, and semantics](docs/K3_CANONICAL_FOUNDATIONS_AND_ALGEBRA.md)
- [Composite-radix arithmetic in K3](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [Classical mathematics and terminology crosswalk](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md)
- [Reference of fundamental mathematical principles](docs/MATHEMATICAL_FOUNDATIONS_REFERENCE.md)

This confirms only the reference tests that actually execute. It does not prove the whole theory, complete the migration or establish a production runtime. The verified scope is recorded in [DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md). New executable support logic must not expand Kaskad beyond its mathematical role.

Numerical results must include the code revision, parameters, data, method, hardware and error bounds. Unverified performance figures are not published.

## Research integrity and citation

The corpus distinguishes author formulation, written proof, independent review, computational evidence and external scientific reception. Do not promote a conjecture to a theorem, a test to a proof, or an internal document to external peer review.

Citation metadata: [CITATION.cff](CITATION.cff) · [BibTeX](CITATION.bib) · [Authorship and provenance policy](docs/ATTRIBUTION_AND_RIGHTS.md).

As of this revision, no DOI or arXiv identifier has been assigned to the repository. Do not claim external publication, peer review or recognition without a verifiable source.

## Structure and contribution

Main areas: docs/ for theories, methodology and registries; schemas/ for machine-readable contracts; tests/ for reference checks; formal/ and research/ for formal materials and independent programs; book/ for the editorial library; site/ for the web atlas.

Read [CONTRIBUTING.md](CONTRIBUTING.md) before changes. Security is governed by [SECURITY.md](SECURITY.md). The repository is distributed under the [Apache License 2.0](LICENSE).

---

The workflow uses a GitHub-hosted runner labelled ubuntu-latest,
actions/checkout v4, and actions/setup-node v4. This documents the current
CI configuration; it is not a fully locked environment for a numerical
research experiment. Research computations should record exact tool
versions, source revision, precision and rounding settings, input data and
SHA-256 checksums, plus the PRNG and seed for stochastic procedures.

## Data and experimental results

The inspected repository tree contains no published dataset, archive of
experimental measurements, benchmark tables, or checksums for such data. The
primary work is mathematical and theoretical. Therefore, this README does
not invent dataset links, training results, run counts, or statistical
intervals.

Any future computational or empirical result should include at least:
experiment identifier, theory version, Git revision, algorithm version,
environment, input checksum, parameters, precision and rounding mode, PRNG
and seed, timestamp, output artifacts, and verification status. Raw data,
derived data, and analysis results should be stored separately.

## Metrics and hardware requirements

For theoretical results, the primary criteria are correctness of definitions,
completeness of assumptions, validity of proofs, and accuracy of classical
correspondences. Units must be stated wherever physical or numerical
quantities are introduced.

This revision reports no hardware measurements, model training, inference
time, algorithm performance, or comparison against SOTA and baseline
methods. Hardware specifications are not applicable to the theoretical
results; future computational experiments must publish hardware details
together with the relevant protocol.

## Integrated mathematical extensions (2026-11-28)

The Kaskad corpus now includes the ordered K3 arithmetic monograph, directed positional composition, the two-channel \(2^3\times5^3\) geometry of radix 1000, and the ten-layer K3-M profile morphology. Chumny Verdict CV-1 1.1.0 adds an idempotent projection (P_c) while preserving the raw integer evaluation and ordinary equality.

Applied mathematical sources are documented separately: [DAK](docs/DAK_SYSTEM_MATHEMATICS.md), [Reaper](docs/REAPER_MATHEMATICAL_FOUNDATIONS.md), and [VentuSample audio mathematics](docs/VYUNENKO_AUDIO_MATHEMATICS.md). These are mathematical models and crosswalks, not claims that their source projects are implemented in Kaskad.

See the [CRT completion and infinite cascades](docs/K3_CRT_IDEMPOTENTS_AND_INFINITE_CASCADES.md), the [scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md), the [full document register](docs/INDEX.md), and the [language register](docs/LANGUAGE_REGISTER.md). The canonical K3 radix, coefficient domain, separator and positional-zero semantics are unchanged.

## License and attribution

The repository contains the [Apache License 2.0](LICENSE). Separate dataset
or model licences are not declared in the current tree. Rights and terms for
third-party materials must be identified separately.

Use the BibTeX entry above for citation and record the commit hash that
corresponds to the document version used. Do not provide a DOI, SWHID, or
archived-version identifier until one has actually been registered.

## Contributing and reporting issues

For a mathematical issue, include the exact document and section, the
statement under discussion, all assumptions, and either a minimal
counterexample or a checkable derivation. For a computational issue, include
the Git revision, input data or a safe minimal example, parameters, exact
environment, and observed result.

See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution and review guidance and [SECURITY.md](SECURITY.md) for vulnerability reporting. Submit mathematical suggestions with explicit assumptions and checkable reasoning; do not promote a conjecture to a theorem without a separate proof.
