# NEXT-10 · Exponent-to-digit classification

**Repository:** Ivan-VHS/Kaskad  
**Branch:** feat/exponent-digit-classification-20261225  
**Scope:** introduce and integrate a bounded theorem for \(x=z^2+c^0\); preserve mathematical and evidence boundaries.

## Known / Inferred / Unknown

- **Known:** Kaskad is documentation-first and mathematics-first; its claim registry and proof statuses are authoritative. The repository policy forbids treating computation as proof and requires definitions, theorems, counterexamples, indexes and source links to remain consistent.
- **Known:** the intended parentheses are exponent notation, so the expression is \(x=z^2+c^0\).
- **Inferred:** an integer-domain theorem is the natural primary interpretation because the claim concerns decimal digits; the note will separately record the real-domain variant.
- **Unknown:** whether the original request intended \(x\) as the literal printed character or as the denoted value. The document will distinguish both and will not assert that a letter glyph changes its class.

## Ten-stage rolling forecast

| # | Stage / outcome | Dependency and evidence gate | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|
| 1 | Inspect Kaskad agreements, architecture, proof index, claim schema and CI | Read AGENTS.md, ARCHITECTURE.md, NEXT10_DEVELOPMENT_FORECAST.md, registry schema and claim workflow | If a local rule conflicts, repository rule controls | High | Verified |
| 2 | Fix formula parsing and mathematical domains | State \(x=z^2+c^0\), \(z\in\mathbb Z\), \(c\in\mathbb Z\setminus\{0\}\), and \(D_b\) | Do not silently assign a value to \(0^0\) | High | Verified |
| 3 | Prove the general-base classification theorem | Derive \(x\in D_b\\iff |z|\le\\lfloor\\sqrt{b-2}\\rfloor\) in the research note | Check necessity and sufficiency separately | High | Verified |
| 4 | Derive the decimal specialization and exact value set | Set \(b=10\), enumerate the five allowed integer \(z\) values and calculate the results | Avoid claiming all decimal digits are attainable | High | Verified |
| 5 | Formalize syntax/value distinction and counterexample boundaries | Separate the glyph x from \(\operatorname{val}(x)\); include \(z=3,c=1\) witness | Do not claim the letter glyph becomes a digit | High | Verified |
| 6 | Register definitions, theorems and counterexample in the canonical claim registry | Stable IDs, source paths, dependencies, theorem scopes and evidence statuses | Do not mark the proof independently reviewed or machine-checked | High | Verified |
| 7 | Update research navigation and formula cross-links | Main documentation index, proof index, root README and original cascade formulas | Avoid changing K3 axioms or radix | High | Verified |
| 8 | Validate JSON structure, unique IDs, dependency references and acyclicity | Parse the updated registry and run equivalent graph invariants; repository CI remains authoritative | If graph validation fails, fix registry before PR | High | Verified |
| 9 | Open PR and inspect relevant GitHub Actions checks | PR must include registry workflow; inspect run state and logs | Report pending or unavailable checks as not verified | Medium | Predicted |
| 10 | Review full diff, compare branch with main and report exact outcome | Confirm changed paths, commit, PR, CI and any remaining limitations | Do not merge without requested review/approval | High | Predicted |

## Acceptance criteria

- The general-base theorem is stated with explicit assumptions and a complete two-way proof.
- The decimal result is exactly \(z\\in\\{-2,-1,0,1,2\\}\), with output set \(\{1,2,5\}\).
- The literal-letter versus numeric-value distinction is explicit.
- The unbounded-\(z\) counterexample and \(c=0\) boundary are recorded.
- The canonical claim graph has no duplicate IDs, dangling dependencies, self-dependencies or cycles.
- No claim is described as independently reviewed or machine-verified without evidence.
