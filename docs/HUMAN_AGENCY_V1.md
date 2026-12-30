# Human Agency — Kaskad Research Workspace

The Python module `src/kaskad_k3/agency.py` applies revision and collaboration primitives to research claims without confusing software state with mathematical proof.

## Implemented

- Revisions, source-preserving history, restore and stale-safe what-if review.
- Open JSON export/import with SHA-256 integrity checks.
- Deterministic shared research operations.
- Claim explanation with evidence source identifiers and explicit finite-computation warning.
- Privacy receipts, scoped/expiring context, attention budget and a read-only extension allowlist.

## Verify

```sh
python -m unittest tests.test_agency -v
```

## Boundaries

This workspace does not promote conjectures to theorems, create proof certificates or alter K3 arithmetic. Mathematical status remains governed by the canonical claim registry, assumptions and reviewed proof records. Hash checks detect corruption; they are not signatures.
