# Kaskad research and computational-support agreement

Kaskad is a mathematical research corpus. Its definitions, axioms, claims, theorems, proofs, counterexamples, notation, citations and source documents are the authoritative research material.

## Permanent scope

- Keep Kaskad documentation-first and mathematics-first. Do not turn it into an OS, IDE, programming language, application or general-purpose software product.
- The native implementation languages for optional executable support tools are Reaper and Pytyliki only.
- Reaper may own research workflow orchestration, typed record/claim validation, source indexing and deterministic report assembly.
- Pytyliki may own bounded exact arithmetic, finite enumeration, numeric kernels and reproducible reference-vector processing.
- Domain-specific mathematical notation and formal systems remain scientific source material. Do not flatten or rewrite them to fit Reaper syntax.

## Migration rules

- Existing Python, JavaScript/MJS and shell tools are compatibility/bootstrap sources. Do not add new third-language validators, generators, tests or runtime dependencies.
- Retire an existing support tool only after its Reaper/Pytyliki replacement produces equivalent validated output and preserves IDs, links, dependencies and provenance.
- Markdown, LaTeX, BibTeX, citations, schemas, JSON data and figures are scientific/documentation artifacts, not executable product code.
- Never modify a theorem, proof, axiom, definition or research claim as a side effect of a software migration.
- Computation and finite verification do not replace proof. Never promote a conjecture or computational observation to a theorem based on tool output.
- Preserve epistemic statuses as distinct values and preserve exact arithmetic for discrete results. Label numerical estimates with units, precision, rounding mode and error bounds.

## Verification and attribution

- Keep exact reference vectors and boundary/overflow fixtures for every migrated calculator.
- Pin algorithm versions, seeds, dataset checksums and source revisions for computational experiments.
- Distinguish proof evidence, finite exhaustive verification, computational observation and numerical approximation in every report.
- Preserve authorship, upstream attribution, citations and licenses.
- Keep PRs narrow and reviewable; report exact validation evidence and do not claim an unexecuted check.

## Architectural naming

Apply [Infernal Style naming standard](docs/INFERNAL_NAMING_STANDARD.md) to code and repository structure. For every candidate rename, record the A/B/C alternatives, selected name, rationale, compatibility impact and verification. Preserve established language conventions, public contracts and repository-specific boundaries; do not rename for decoration.
