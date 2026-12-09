# Contributing to Kaskad

Kaskad develops the Vyunenko Theory of K3 cascade numbers. Contributions must
preserve the fixed base, canonical syntax, exact integer semantics, and the
distinction between definitions, proved results, conjectures, and research plans.

## Mathematical contract

The base system is fixed at:

- radix: 1000;
- coefficient range: 0 through 999;
- group separator: k;
- finite positional value: sum of coefficient[i] times 1000 raised to i;
- coefficient vectors are indexed from the least-significant group in code;
- a terminal k in canonical text denotes exactly one omitted zero group.

Do not silently introduce another radix, mixed-radix behavior, fractional groups,
or a new meaning for k. Any change to the mathematical semantics requires an
explicit versioned specification change and updates across the theory, syntax,
crosswalk, reference implementation, and tests.

Use the [Kaskad Institute Charter](docs/KASKAD_INSTITUTE_CHARTER.md) and the [current mathematical status record](docs/DEVELOPMENT_STATUS.md#4-mathematical-status).

Keep these axes separate:

- Mathematical: definition, conjecture, proof written, independent proof review, formal proof checking.
- Computational: procedure specified, executed on an exact commit, finite exhaustive verification, independent reproduction.
- Implementation: not implemented, specified only, partial, implemented, conformance checked in a stated scope.
- External reception: preprint, submitted work, peer-reviewed publication, independent use or citation.
- Institutional/legal: only externally documented registration or accreditation; repository naming does not create it.

A test run is not a proof. A finite enumeration proves a universal claim only when its entire finite domain is exhausted and the checked predicate matches the claim. CI validates only the checks actually executed on the identified commit. An application model does not inherit theorem status from the theory to which it is mapped.

Every theorem needs explicit domains, quantifiers, assumptions, dependencies and a complete proof. Every new construction needs a signature, semantics, examples, edge cases and a classical mathematical crosswalk. Missing independent review must remain visible; an author cannot certify their own work as independently reviewed.

## Institute research workflow

Kaskad is organized as a repository-native virtual research institute. The charter is an internal governance model, not a claim of legal incorporation, academic accreditation or external scientific recognition.

Before a substantial research change:
1. Identify the primary theory and canonical source; do not merge independent axiomatics.
2. State the exact question, domain, assumptions, expected result and possible counterexample.
3. Check classical definitions and results before making novelty or priority claims.
4. Add/update stable claim IDs, dependencies and proof obligations.
5. Separate mathematical proof from computational, implementation and empirical evidence.
6. Request independent review for any status claiming independent verification.
7. Update the primary document, claim registry, schemas, index, language register and dependent material in the same coordinated change where applicable.

A GitHub PR review is useful project review, but is not automatically academic peer review. Preserve reviewer, date, scope, exact revision and report for every independent assessment. Use the [main consolidation protocol](docs/KASKAD_CENTRAL_CONSOLIDATION.md) when a change affects multiple documents or research tracks.

### Evidence and maturity

- **Mathematical:** definition, conjecture, proof written, independent proof review, formal proof checking.
- **Computational:** procedure specified, executed on an exact commit, finite exhaustive verification, independent reproduction.
- **Implementation:** not implemented, specified only, partial, implemented, conformance checked in a stated scope.
- **External reception:** preprint, submitted work, peer-reviewed publication, independent use or citation.
- **Institutional/legal:** only externally documented registration or accreditation; repository naming does not create it.

### Claim classification

1. Definition or convention.
2. Postulate.
3. Theorem with a complete proof.
4. Corollary with its dependency.
5. Conjecture or open problem.
6. Computational observation or finite test result.

A test run is not a proof. A finite enumeration proves a universal claim only when its entire finite domain is exhausted and the checked predicate matches the claim. CI validates only checks executed on the identified commit. An application model does not inherit theorem status from the theory to which it is mapped.

Every theorem needs explicit domains, quantifiers, assumptions, dependencies and a complete proof. Every construction needs a signature, semantics, examples, edge cases and a classical mathematical crosswalk. Missing independent review must remain visible; an author cannot certify their own work as independently reviewed.

## Working on the reference implementation

The implementation uses only the Python standard library.

Run the test suite from the repository root:

~~~~sh
PYTHONPATH=src python -m unittest discover -s tests -v
~~~~

On Windows PowerShell:

~~~~powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
~~~~

Compile-check the package and tests:

~~~~sh
PYTHONPATH=src python -m compileall -q src tests
~~~~

Every behavior change must include tests for:
- canonical and noncanonical inputs;
- zero, one-group and multi-group values;
- negative values and signed intermediate coefficients;
- carry and borrow across group boundaries;
- exact preservation of the weighted value;
- divisibility and residue edge cases when affected.
