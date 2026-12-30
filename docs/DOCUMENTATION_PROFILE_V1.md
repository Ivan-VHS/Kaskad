# Kaskad — Documentation Profile v1

> **Purpose:** make every Kaskad research page self-contained, mathematically legible and honest about proof status, while preserving formulas, assumptions, definitions and computational boundaries.
>
> **Role:** repository-specific editorial profile. The shared normative rules live in [Ivan-VHS Unified Documentation and Semantics Standard v1.3](https://github.com/Ivan-VHS/DAK/blob/docs/standalone-visual-documentation-v1/docs/UNIFIED_DOCUMENTATION_STANDARD.md).

## Reader context

Kaskad is a mathematical research corpus and K3 positional-system workbench. Research documents must distinguish the repository's definitions and authored notation from established mathematical results and from statements that have independent proofs.

## Facts every relevant page must keep explicit

- Define every symbol, index, domain, parameter, base, operation and quantifier before relying on it.
- State assumptions and excluded cases next to the claim they constrain.
- Preserve the positional base and grouping rules exactly. In the K3 positional system, B = 1000 = 10^3; k separates adjacent thousand-based positional groups and is **not** a multiplication sign.
- Mark each statement as a definition, conjecture, proposed claim, lemma, theorem, proof, computational observation or open question.
- Separate a proof from finite computation, simulation, numerical evidence and analogy. A test supports only the cases it exercises.
- Give exact domain restrictions, counterexamples, boundary cases and unresolved proof obligations.
- Preserve units, precision, normalization, rounding and reproducibility details in computational examples.

## Recommended visual treatment

| Document subject | Useful visual |
|---|---|
| Positional notation | Worked place-value table with each group and its weight. |
| Derivation | Dependency graph from definitions and assumptions to lemmas and conclusions. |
| Classification | Case table listing domains, conditions, result and excluded boundary. |
| Computation | Reproducible input/output table, with parameters and precision stated. |
| Open problem | Claim / known evidence / missing proof / next verification matrix. |

## Self-contained page pattern

1. At a glance: question, document role and claim status.
2. Definitions and notation: symbols, domains and conventions.
3. Assumptions: explicit premises and scope.
4. Statement or model: exact formulas and logical quantifiers.
5. Derivation or evidence: proof steps or reproducible computation, clearly separated.
6. Boundaries: counterexamples, non-claims and open obligations.
7. Reproduction and references: exact commands, inputs, versions and source references.

## Acceptance

- [ ] No symbol, base, operator or custom term is left undefined.
- [ ] The reader can identify which statements are proved and which remain conjectural or computational.
- [ ] Formulae, quantifiers, assumptions and boundary conditions are unchanged by editorial simplification.
- [ ] A worked example can be followed without opening another page.
- [ ] Any diagram encodes a defined relation and does not imply a proof.
