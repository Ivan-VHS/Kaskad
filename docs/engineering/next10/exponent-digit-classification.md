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
| 9 | Open PR and inspect relevant GitHub Actions checks | PR #527 is open; K3 claim graph and scientific review workflows are queued; Merge Conveyor had startup_failure with no job created | Report queued checks as pending and the startup failure as infrastructure/workflow evidence, not theorem failure | Medium | In progress |
| 10 | Review full diff, compare branch with main and report exact outcome | Diff inspected: seven files, one commit at initial review; PR #527 open, branch mergeable, checks not complete | Do not merge until applicable checks and review requirements are resolved | High | In progress |

## Expanded mathematical method set

Use only the relevant concepts from the owner's attached catalogue: set membership and iff logic; ordered integer/real arithmetic; modular number theory modulo 16; finite maps and images; sign-equivalence classes; cardinality; induction for the recurrence \(a_{s+1}=a_s+2s+1\); and exact counterexamples. Do not add unrelated analysis/topology/stochastics or claim nonexistent homomorphisms.

The research note has been extended with:
- an independent residue-class restriction for decimal outputs;
- the K3 radix-1000 specialization and 32-value coefficient set;
- the minimum-base theorem \(b_{\min}=z^2+2\);
- an injectivity/cardinality proof and a sign-quotient bijection;
- an explicit convention split for the \(0^0\) boundary.

## Acceptance criteria

- The general-base theorem is stated with explicit assumptions and a complete two-way proof.
- The decimal result is exactly \(z\\in\\{-2,-1,0,1,2\\}\), with output set \(\{1,2,5\}\).
- The literal-letter versus numeric-value distinction is explicit.
- The unbounded-\(z\) counterexample and both (0^0) conventions are recorded.
- The canonical claim graph has no duplicate IDs, dangling dependencies, self-dependencies or cycles.
- No claim is described as independently reviewed or machine-verified without evidence.
- The K3 base-1000 specialization, residue lemma, minimum-base theorem and quotient-set bijection are registered with explicit scopes.

## Latest observation

- Pull request: https://github.com/Ivan-VHS/Kaskad/pull/527
- Initial implementation commit: 535d4cf073a8513f4f3b0f48c48fc3f920c6f73b
- PR state at observation: open, mergeable, not merged.
- K3 claim dependency graph: queued.
- Scientific review gate: queued.
- Merge Conveyor: startup_failure before a job was created.
- CI is pending; no CI pass is claimed.


## Latest mathematical expansion

- General theorem: unchanged and proved for \(z\in\mathbb Z\), \(c\in\mathbb R^\times\).
- Decimal specialization: exact output set \(\{1,2,5\}\).
- K3 specialization: 32 coefficient values, with maximum 962.
- Number-theoretic cross-check: square residues modulo 16.
- Algebraic boundary: the main statement excludes \(c=0\), but an empty-product convention defining \(0^0=1\) extends it without changing the conclusion.
- Function/cardinality layer: injectivity on nonnegative indices and bijection from sign-equivalence classes to the output set.
- These are analytic proofs in the document; independent review and machine-checked proof remain unrecorded.
