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

Cite a specific Git revision. Metadata: [CITATION.cff](CITATION.cff) and [CITATION.bib](CITATION.bib). License: [Apache-2.0](LICENSE).

## CV-P and mathematical knowledge transitions

[CV-P](docs/CHUMNY_VERDICT_THEORY.md) preserves the ordinary numeric evaluation and records a separate verdict projection after expression evaluation. The [Mathematical Knowledge Transition Model](docs/MATHEMATICAL_KNOWLEDGE_TRANSITION_MODEL.md) tracks claims, evidence, revisions and research-status changes. Neither extension changes K3 positional arithmetic.
