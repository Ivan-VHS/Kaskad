# Kaskad

<p align="center"><img src="assets/ivan-vhs-brand.svg" alt="Ivan-VHS — Kaskad" width="100%"></p>

**Mathematics with explicit assumptions, traceable claims, and honest proof boundaries.**

Kaskad is a versioned mathematical research corpus. It connects definitions, axioms, conjectures, theorems, proofs, counterexamples and computational evidence through stable identifiers and explicit dependencies.

Its central research route is [V'yunenko Theory](docs/VYUNENKO_THEORY.md) and the K3 positional core. Independent research programs retain their own objects, assumptions and limits; shared documentation does not merge them into one axiom system.

[V'yunenko Theory](docs/VYUNENKO_THEORY.md) · [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) · [Claim registry](docs/K3_CLAIM_REGISTRY.json) · [Research index](docs/INDEX.md) · [Scientific standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) · [Documentation](docs/README.md)

![Kaskad mathematical research atlas — navigation graphic, not an application screenshot](assets/kaskad-jade-atlas.svg)

## K3 in one minute

**Base:** `B = 1000 = 10³`.

**Canonical coefficients:** `D_B = {0, 1, …, 999}`.

**Positional value of a finite cascade:**

`Val_K3(a_m, …, a_0) = Σ_{i=0}^{m} a_i × 1000^i`

*Read aloud:* the value of the cascade is the sum of each coefficient multiplied by one thousand raised to the power of its position.

The symbol `k` separates adjacent groups and advances to the next power of the base. It is a positional delimiter, not a multiplication sign. Zero positions carry structural information and must not be removed or rearranged casually. The [canonical syntax specification](docs/K3_CANONICAL_SYNTAX.md) defines the exact writing, import and normalization rules.

K3's arithmetic value is consistent with ordinary integer arithmetic. The research object is the positional organization, canonical representation and structures built around cascades. Novelty is not inferred from terminology; each proposed construction needs precise definitions, comparison with established mathematics and proof.

## Rigor is part of the data model

A mathematical claim should expose enough information to reconstruct its basis:

- object, type, domain and units;
- assumptions and dependencies;
- epistemic status and evidence type;
- proof, or an explicit statement that proof is missing;
- counterexamples, limitations and open obligations;
- sources, version and correction history.

The corpus distinguishes different kinds of knowledge:

| Material | What it establishes |
|---|---|
| Definition or postulate | Introduces an object or fixes a foundation |
| Theorem with proof | Establishes a conclusion under stated assumptions |
| Conjecture or open problem | Records work that remains unresolved |
| Independent review | Assesses a proof separately from its author's presentation |
| Finite computational test | Checks only the enumerated inputs and cases |
| Experimental observation | Records an observed result under specified conditions |

A passing test is not a mathematical proof. A written proof is not evidence that independent review is complete. Use the claim registry and the primary source document to establish the status of an individual claim.

## Research structure

- **V'yunenko Theory and K3.** Positional foundations, syntax, arithmetic, structural properties and formal extensions.
- **Claim registry and dependency graph.** Stable identifiers, typed relations, statuses and source traceability.
- **Proofs and counterexamples.** Statements, applicability conditions, boundaries and review obligations.
- **Independent research programs.** Gauss Sea and other programs retain separate foundations unless a rigorous mathematical mapping is supplied.
- **Applied models.** Transfer mathematical structures into specific domains without replacing proof or engineering verification.
- **Computational evidence.** Reference vectors, reproducible inputs and checked implementations support only the cases they cover.
- **Mathematical library.** Reader-facing editions derive from primary sources and do not create a competing statement of the theory.

Start with the [research materials map](docs/INDEX.md), then read [V'yunenko Theory](docs/VYUNENKO_THEORY.md), [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md), the [claim registry](docs/K3_CLAIM_REGISTRY.json) and [counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md).

## Computational policy and reproducibility

Kaskad is a mathematical research corpus, not an operating system, general-purpose programming language or standalone IDE. Executable tools are supporting infrastructure for exact calculations, finite checks and reproducible experiments; they do not change the epistemic status of a mathematical claim.

New Kaskad-owned executable logic is restricted to **Reaper and Pytyliki**: Reaper owns canonical mathematical semantics; Pytyliki provides native verification and systems support. Do not add new Python, JavaScript or TypeScript implementation logic. Legacy files and associated runtime/CI wiring still remain in the current repository; migration is not complete. Removal requires semantic and evidence parity, CI migration and reproducibility from a clean checkout. See the [native language policy](docs/NATIVE_LANGUAGE_POLICY.md).

## Documentation map

| Area | Canonical entry |
|---|---|
| Research programs and mathematical navigation | [Research index](docs/INDEX.md) |
| K3 mathematical source | [V'yunenko Theory](docs/VYUNENKO_THEORY.md) |
| Grammar and canonical representation | [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md) |
| Machine-readable claim statuses | [Claim registry](docs/K3_CLAIM_REGISTRY.json) |
| Scientific documentation requirements | [Scientific standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) |
| Proof and epistemic methodology | [Formal epistemic framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md) |
| Formula-to-implementation traceability | [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md) |
| Native implementation policy | [Reaper/Pytyliki policy](docs/NATIVE_LANGUAGE_POLICY.md) |
| Editorial publications | [Kaskad mathematical library](book/README.md) |
| Authorship and rights | [Attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md) |

Read [CONTRIBUTING.md](CONTRIBUTING.md), the [scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) and the [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md) before proposing changes. Mathematical corrections must remain traceable; accepted ADRs are not silently rewritten.

Kaskad is distributed under the [Apache-2.0 License](LICENSE). Preserve authorship, bibliographic citations and third-party notices.

**Precision in foundations. Honesty in proof. Reproducibility in computation.**
