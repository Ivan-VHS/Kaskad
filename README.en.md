<div align="center">
  <img src="assets/kaskad-jade-atlas.svg" alt="Kaskad jade mathematical atlas" width="100%" />
  <p><strong>MATHEMATICS · DEFINITIONS · PROOFS</strong></p>
  <p><sub>K3 CORE · INDEPENDENT RESEARCH PROGRAMS · TRACEABLE EVIDENCE</sub></p>
</div>

<p align="center">
  <a href="docs/INDEX.md">RESEARCH MAP</a> ·
  <a href="site/index.html">WEB ATLAS</a> ·
  <a href="docs/VYUNENKO_THEORY.md">V'YUNENKO THEORY</a> ·
  <a href="docs/JADE_ATLAS_STYLE.md">VISUAL CODEX</a>
</p>

# Kaskad

**Mathematics you can trace—from the first definition to the limits of a proof.**

Kaskad is a permanent mathematical research corpus. Theories, definitions, axioms, conjectures, proofs, counterexamples and computational evidence form one connected, inspectable system. Every object has context, every claim carries assumptions and a status, and every dependency has a traceable basis.

<table>
  <tr>
    <td width="34%"><strong>MATHEMATICAL CORE</strong><br/>V'yunenko Theory · K3 · independent research programs</td>
    <td width="33%"><strong>K3 CANON</strong><br/><code>B = 1000</code> · exact integer semantics</td>
    <td width="33%"><strong>SCIENTIFIC RIGOR</strong><br/>Claim-level status · proof dependencies · verification boundaries</td>
  </tr>
</table>

<p align="center">
  <strong>Apache-2.0</strong> · <strong>RU / EN / UK / 中文</strong> · <strong>Cascade Edition 1.0.0</strong>
</p>

[Русский](README.md) · [English](README.en.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

<details>
  <summary><strong>Contents</strong></summary>

  - [1. The research corpus](#overview)
  - [2. The canonical K3 core](#k3-core)
  - [3. Claim and evidence status](#claim-status)
  - [4. Where to begin](#research-map)
  - [5. Computational reproducibility](#reproducibility)
  - [6. Repository architecture](#repository-layout)
  - [7. Sources and citation](#citation)
  - [8. Governance and license](#governance)
</details>

<a id="overview"></a>
## 1. The research corpus

The corpus is centered on **V'yunenko Theory** and the **K3 system**, alongside independent mathematical programs, formal research tools, claim registries and an editorial library.

- **Canonical K3 core.** A positional system with radix 1000, canonical coefficients, a precise syntax, arithmetic and explicit semantics.
- **V'yunenko Theory.** A research corpus of definitions, formulas, domains of applicability, classical correspondences and open questions.
- **Independent programs.** Gauss Sea, K3-Ω, CV-1 and other directions retain their own signatures, assumptions and proof obligations. They are not merged into one axiom system without an explicit mathematical mapping.
- **Registries and graphs.** Claims, proofs, counterexamples and dependencies have distinct identifiers and traceable relationships.
- **Classical crosswalks.** Dedicated documents distinguish agreement with an established result from specialization, a new definition or an analogy that remains unproved.
- **Computational evidence.** Reference vectors, finite checks and reproducible experiments support only the cases and domains actually examined.
- **Mathematical library.** Editorial editions refer to canonical sources and do not create a competing version of the theory.

### Repository functionality model

KASKAD-RFM describes repository functionality through twenty coordinates: typed capabilities, dependencies, resource constraints, implementation states and a multidimensional completeness vector. In the current model, all coordinates are `PARTIAL` and the parametric profile is `UNASSESSED`. This describes the model; it does not claim completed implementation.

[Mathematical specification](docs/REPOSITORY_FUNCTIONAL_MATHEMATICS.md) · [Machine-readable model](docs/REPOSITORY_FUNCTIONAL_MODEL.v1.json) · [JSON Schema](schemas/kaskad-repository-functional-model.v1.schema.json)

<a id="k3-core"></a>
## 2. The canonical K3 core

The system radix is:

$$
B = 1000 = 10^3 = 2^3\cdot5^3,
\qquad
D_B = \{0,1,\ldots,999\}.
$$

A finite coefficient profile and its value are defined by:

$$
a=(a_0,\ldots,a_m),\quad a_i\in D_B,
\qquad
\operatorname{Val}_{K3}(a)=\sum_{i=0}^{m}a_iB^i.
$$

**These conventions must remain distinct:**

| Object | Canonical meaning |
|---|---|
| `B` | Numeric radix (1000) |
| `k` | Lexical separator between adjacent groups; not a radix, multiplier or number |
| `S_B` | Separately defined positional-shift operator |
| `a_i` | Coefficient at position `i`, with 0 ≤ a_i ≤ 999 in canonical form |

Coefficient vectors are indexed from least significant to most significant; textual groups are written from most significant to least significant. For example, `50k0k` has profile `(0, 0, 50)` and value `50 × 1000² = 50,000,000`. The symbol `k` separates groups only.

The strict grammar, K3-PAD/K3-RAW modes, positional shift and structural semantics are defined in [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) and its companion documents. Do not introduce a new meaning for `k`, another radix or a different normalization without a reviewed, versioned change to the canon.

**Core specification:** [KASKAD Mathematical-Computational Core](docs/KASKAD_MATHEMATICAL_COMPUTATIONAL_CORE.md) — K3 models, formulas, domains, invariants and computational architecture.

**Research extension:** [Logarithmic Cascade Response Model Φ](docs/KASKAD_LOGARITHMIC_CASCADE_PHI_MODEL.md) — a separate model with its own assumptions and statuses. Inclusion in the corpus does not make it established theory.

<a id="claim-status"></a>
## 3. Claim and evidence status

Kaskad does not reduce credibility to a color, badge or single percentage. Status belongs to an individual claim, its assumptions and an identified source revision.

| Category | Meaning |
|---|---|
| Axiom / definition | A starting proposition or exact introduction of an object; not a theorem by itself |
| Assumption | A condition on which a particular conclusion depends |
| Lemma / theorem / corollary | A proved result with explicit domains, quantifiers, dependencies and proof |
| Conjecture | An open claim; checks do not automatically turn it into a theorem |
| Counterexample | An admissible object that refutes a proposed general statement |
| Finite exhaustive verification | A check covering the entire explicitly specified finite domain |
| Computational / empirical observation | A result of a particular computation or measurement protocol |
| Numerical estimate / heuristic | An approximation or search method requiring accuracy and applicability bounds |

Independent status axes are maintained in parallel:

- **Mathematical:** formulation, proof, independent proof review and formal proof checking.
- **Computational:** procedure specification, execution on a specific revision, exhaustive verification and independent reproduction.
- **Engineering:** implementation state and the verified scope of conformance.
- **External scientific reception:** preprint, submission, peer-reviewed publication and independent use.
- **Institutional and legal:** documented facts only.

A passing test is not a proof. CI confirms only checks actually executed on a specific commit. Finite enumeration proves a general claim only when the relevant finite domain is exhausted and the checked predicate matches the claim exactly.

Sources of truth: [Formal epistemics and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md), [scientific mathematical documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md), [development status](docs/DEVELOPMENT_STATUS.md).

<a id="research-map"></a>
## 4. Where to begin

| Route | Documents |
|---|---|
| Main navigation | [Mathematical materials map](docs/INDEX.md) · [Documentation index](docs/README.md) |
| Canonical theory | [V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 syntax](docs/K3_CANONICAL_SYNTAX.md) |
| Claims and boundaries | [K3 claim registry](docs/K3_CLAIM_REGISTRY.json) · [Counterexamples and applicability boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) |
| Proof and methodology | [Formal epistemics](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) · [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| Independent programs | [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md) · [Classical mathematics crosswalk](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md) |
| Consolidation and governance | [Central consolidation](docs/KASKAD_CENTRAL_CONSOLIDATION.md) · [Development status](docs/DEVELOPMENT_STATUS.md) |
| Editorial library | [Mathematical library](book/README.md) |

[Open the Kaskad web atlas](site/index.html) for a separate visual presentation of the corpus. Canonical mathematical text and claim status remain in their source documents and registries.

<a id="reproducibility"></a>
## 5. Computational reproducibility

The repository contains finite reference vectors, tests, schemas and supporting tools. Their presence supports only the scope that is specified and actually checked; it does not prove the entire mathematical theory.

The `src/kaskad_k3/` package, Python tests and some scripts are retained as **legacy/bootstrap** compatibility material during migration. The following command runs only the existing reference-test suite:

~~~bash
PYTHONPATH=src python -m unittest discover -s tests -v
~~~

This is not evidence that migration is complete, that a production runtime exists, or that a mathematical claim is proved. A configured workflow is not evidence that it passed for the current revision; actual verification boundaries are recorded in [DEVELOPMENT_STATUS.md](docs/DEVELOPMENT_STATUS.md).

Under the repository agreement, new executable support logic belongs in **Reaper** or **Pytyliki**. Do not add new Python/JavaScript validators, generators, tests, build logic or runtime dependencies. A legacy tool may be retired only after an equivalent replacement preserves validated results, identifiers, links, dependencies and provenance.

Numerical results and benchmarks must include the code revision, parameters, data, measurement method, hardware and error bounds. Unverified performance figures are not published in this README.

<a id="repository-layout"></a>
## 6. Repository architecture

The repository separates canonical mathematical sources, research materials, computational evidence and supporting tools.

~~~text
Kaskad/
├── docs/              # Canonical theories, methodology, registries and navigation
├── schemas/           # JSON Schema for machine-readable contracts
├── tests/             # Reference/conformance tests and reference vectors
├── scripts/           # Existing validation and graph-generation tools
├── src/kaskad_k3/     # Legacy/bootstrap reference package
├── formal/            # Formal materials
├── research/          # Independent research directions
├── book/              # Editorial mathematical library
├── site/              # Web atlas and local styles
├── assets/            # Local SVG artwork
├── federation/        # Ecosystem relationship materials
├── project-contract.json
├── quality-mathematics.json
└── quality-computation.json
~~~

The full boundary and dependency map is in [REPOSITORY_ARCHITECTURE.md](docs/REPOSITORY_ARCHITECTURE.md). Canonical theory is not duplicated in book or visual editions: derived materials must point back to the authoritative source.

### Ecosystem relationships

[Reaper](https://github.com/Ivan-VHS/Reaper), [Pytyliki](https://github.com/Ivan-VHS/Pytyliki), [DAK](https://github.com/Ivan-VHS/DAK), [OPlague](https://github.com/Ivan-VHS/OPlague) and [VentuSample](https://github.com/Ivan-VHS/VentuSample) may connect to Kaskad through explicitly described, typed mathematical models and crosswalk documents. Such a correspondence does not by itself create software integration or a runtime dependency.

Kaskad remains an independent mathematical repository. Describing a possible bridge does not mean that it has been implemented.

<a id="citation"></a>
## 7. Sources and citation

Repository citation metadata is maintained in:

- [CITATION.cff](CITATION.cff) — machine-readable citation metadata;
- [CITATION.bib](CITATION.bib) — BibTeX entry;
- [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md) — authorship, provenance and third-party materials.

As of this README revision, no DOI or arXiv identifier has been assigned to the repository. Do not claim one, or claim external publication or peer review, without a confirming source.

<a id="governance"></a>
## 8. Governance, security and license

Read [CONTRIBUTING.md](CONTRIBUTING.md) before proposing changes. Security reports are governed by [SECURITY.md](SECURITY.md). Authorship, citation and third-party materials are governed by the [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md).

The repository is distributed under the [Apache License 2.0](LICENSE). The license applies to repository materials within its terms and does not replace attribution for third-party mathematical results.

---

<p align="center">
  <strong>Precision in foundations. Coherence in research. Honesty in proof. Reproducibility in computation.</strong>
</p>
