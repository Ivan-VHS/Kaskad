# GitHub Copilot code review instructions

Read `CONTRIBUTING.md`, the relevant definitions, proof records, crosswalks and research-status documents before reviewing. Review the proposed diff against its base; report regressions introduced by this change, not unrelated baseline debt.

## Finding quality

- Report only concrete, mathematically meaningful defects. Anchor each finding to the smallest changed line range and explain the affected definition, assumption, proof step or counterexample.
- Use `[P1]`, `[P2]` or `[P3]` in finding titles. Reserve P1 for contradictions in canonical definitions, invalid proofs or corrupted research records; use P2 for substantive gaps and P3 only for low-impact clarity issues.
- Do not manufacture theorems, citations, proof steps, counterexamples or independent verification. Clearly distinguish a conjecture, an argument, a written proof, a formal proof check and independent review.
- Avoid stylistic nitpicks, speculative generalizations, duplicate findings and generic requests to add tests. Do not approve or merge a pull request.

## Kaskad-specific review

- Check every mathematical claim against explicit definitions, hypotheses, domains, quantifiers and edge cases. Verify that notation is unambiguous and that each implication follows from the stated premises.
- Look for hidden assumptions, circular reasoning, invalid induction steps, unjustified limit/interchange operations, missing existence or uniqueness conditions and counterexamples at boundary values.
- Keep mathematical status separate from computational status, implementation status and external reception. A finite exhaustive computation is not a proof of a general theorem; passing software tests do not certify a mathematical claim.
- Preserve the canonical radix-1000 representation contract where relevant: base 1000, coefficients 0 through 999, numeric radix symbol B, lowercase `k` only as the lexical group separator, most-significant-first text groups and least-significant-first in-memory coefficient vectors.
- Check crosswalks for complete inventories, correct source attribution and faithful preservation of the source theorem's assumptions. Do not claim equivalence when only an analogy or partial correspondence is established.
- Verify that scripts and formalization artifacts reproduce the exact claim they are said to verify, with finite bounds and input assumptions stated.
- Preserve authorship, source attribution, proof provenance and research-status records. Keep conjectures and planned investigations visibly distinct from established results.
