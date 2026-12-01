# Verification tests

The suite checks the retained finite K3 reference implementation and selected
repository-support algorithms. It is computational and structural evidence;
it is not a proof assistant and does not establish unrestricted mathematical
claims.

## Test modules

| Test module | Coverage |
|---|---|
| `test_core.py` | Canonical parsing/formatting, signed normalization, exact arithmetic, divisibility, shifts, serialization, and finite exhaustive ranges |
| `test_vectors.py` | Shared theory/reference vectors, malformed inputs, K3-PAD/K3-RAW profiles, and conformance boundaries |
| `test_review_frontier.py` (legacy module path) | Review-frontier ordering, closed and unresolved prerequisites, status preservation, deterministic output, malformed registries, unknown dependencies, and cycles |
| `test_k3_claim_graph.py` | Structural validation of claim IDs, dependency references, self-edges, duplicate IDs, and cycles in the retained graph checker |
| `test_terminal.py` | Exact finite atomic integration, weighted masses, rational values, K3 conversion boundaries, and postfix LaTeX rendering |
| `test_right_zero_words.py` | Finite tuple-word right projection, empty words, arbitrary tokens, associativity, idempotence, and repeated application |

## Reference data

- `vectors/k3-vectors.json` is the package conformance fixture.
- `docs/K3_REFERENCE_VECTORS.json` is the theory-level expectation corpus.
- Tests load the checked-in vectors; they do not silently generate expected
  answers from the implementation under test.

## Run locally

From the repository root:

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
PYTHONPATH=src python -m compileall -q src tests
```

The retained CI matrix runs these checks on Python 3.11, 3.12, 3.13, and 3.14.
Other repository validators run in their own workflows and are documented in
`scripts/README.md`. A PASS belongs to the exact commit and workflow run that
produced it.

## Evidence boundary

A unit test establishes that a specific implementation passed a specific
finite case. An exhaustive test establishes a result only over the fully
enumerated finite domain and the exact predicate checked. Neither kind of
test replaces a proof for an infinite domain, validates continuous integration
or infinite dynamical systems, nor upgrades a claim's evidence status.
