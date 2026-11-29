# Research automation

- validate-gauss-sea.mjs checks the independent Gauss Sea claim registry, typed statuses, source paths, dependency references and dependency-cycle absence. It does not certify the truth of the registered theorems or external scientific recognition.

- validate-foundation.mjs checks project and quality contracts, notation, documentation standards, multilingual README markers, and base reference-vector arithmetic.
- validate-k3-contract.mjs checks K3 claims and dependency cycles, reference data, catalogue integrity, and selected local links.
- validate-scientific-review-gate.mjs checks the 60-point audit register, unique IDs, evidence-file paths, Markdown traceability and readiness-gate consistency; it does not certify mathematical truth or external review.
- sync_vyunenko_docs.mjs prepares documentation sync updates for dependent repositories; cross-repository writes depend on a configured Actions credential.

A successful validator certifies only checks implemented by that script on the revision where it ran. It does not certify universal theorems or proof-assistant verification.


## K3 claim dependency graph

Regenerate the derived finite dependency graph from the canonical claim registry:

    node scripts/generate-k3-claim-dependency-graph.mjs --write

Check that the committed graph is current:

    node scripts/generate-k3-claim-dependency-graph.mjs --check

The generator rejects duplicate claim IDs, duplicate dependency references, missing dependency IDs, and cycles. It records a topological ordering and does not modify claim statuses or certify proof correctness.
