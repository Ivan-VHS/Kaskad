# Research automation


## 🧸 Kids’ Corner

**What is this?** This folder contains helper programs that check project files, lists and documentation. They are like careful little checkers.

**How do I use it?** Read each script’s purpose and command before running it. Run it from the documented folder and look at its output.

**Remember:** A green documentation check does not prove a mathematical theorem. Some scripts may prepare file changes, so inspect their instructions first.

**Little dictionary:** script = a small helper program; validator = a checker; output = what the checker reports.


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


## Структурная теория KASKAD-SIT

- `node scripts/validate-structural-claims.mjs` — проверяет типы записей, соответствие статусов, источники, предпосылки, паспорта теорем и ссылки.
- `node scripts/generate-structural-claim-dependency-graph.mjs --check` — проверяет актуальность производного графа.
- `node scripts/generate-structural-claim-dependency-graph.mjs --write` — пересоздаёт граф после изменения канонического реестра.

Генератор использует только явно зарегистрированные зависимости. Ни одна из этих команд не является доказателем математических теорем.
