# Engineering Standard 2027 — Kaskad adoption

**Baseline:** [Ivan-VHS Engineering Standard 2027](https://github.com/Ivan-VHS/Reaper/blob/main/.github/ENGINEERING_STANDARD_2027.md), v1.0, 2026-12-28. This record supplements `AGENTS.md`, the mathematical research corpus, epistemic-status rules and source-provenance contracts.

## Repository-specific acceptance rules

1. Keep Kaskad mathematics-first and documentation-first. Optional software exists only to support research, exact computation, validation and reproducible reporting.
2. Never rewrite definitions, axioms, proofs, citations, notation or research claims as a side effect of software migration or cleanup.
3. Keep proof, finite exhaustive verification, computational observation and numerical approximation as distinct evidence classes. A program run does not prove a theorem.
4. Use exact arithmetic for discrete results. For approximations, state units, precision, rounding mode, error bounds and numerical method.
5. Pin algorithm versions, random seeds, dataset checksums and source revisions for computational experiments.
6. Preserve theorem/claim IDs, citations, figure provenance and cross-references through migration. Keep exact reference vectors and overflow/boundary fixtures for every calculator.
7. Reaper owns research orchestration and symbolic/typed claim semantics; Pytyliki owns bounded exact arithmetic and numeric kernels. Do not add third-language validators or generators outside the documented compatibility boundary.
8. Keep site/document builds separate from scientific validation; a successful documentation build does not establish mathematical correctness.

## Existing verification and first improvements

- Recursive tree snapshot: **1,221 entries**; **87** workflow definitions.
- Existing CI runs reference/property tests and a pinned Reaper shell contract. Preserve the exact runtime revision and keep research-evidence checks separate from application-shell checks.
- Audit duplicated documentation, browser, contract and release workflows; remove duplication only after confirming that each scientific and publication contract remains covered.

## GitHub protection gap observed

The active API-visible main ruleset contains only a branch-deletion prohibition. It does not itself declare PR requirements, required status checks or a non-fast-forward prohibition. Classic branch protection could not be read by the connected integration (HTTP 403), so separate protection remains unverified.

**Required settings follow-up:** protect `main` with PRs, non-fast-forward/force-push prevention and actual reference-test/documentation-contract checks. Do not require a hardware or external proof provider that cannot run in the normal CI environment.
