# Kaskad — Product Completion Profile (2027)


> **Portfolio baseline:** [Free Toolchain and Product Quality Standard — 2027](https://github.com/Ivan-VHS/Reaper/blob/docs/free-toolchain-standard-2027/docs/FREE_TOOLCHAIN_AND_PRODUCT_QUALITY_2027.md). The shared contract owns default free toolchains, release evidence and common security gates; this profile defines the product-specific implementation.
**Product boundary:** Mathematics-first research corpus for Vyunenko Theory K3, its exact finite arithmetic and computational reference models. Preserve the distinction between definitions, conjectures, claims, proofs, reviewed results and finite computational evidence.

## Approved implementation stack
- Canonical executable support languages: Reaper for typed research workflow, claim/source validation and deterministic report assembly; Pytyliki for bounded numeric kernels and reproducible finite computations.
- Existing Python/JavaScript/shell programs are compatibility or bootstrap sources only. Do not add new third-language validators, generators, tests or runtime dependencies.
- Use CMake/Ninja/CTest only for existing approved native components; preserve their existing C/C++ contracts rather than expanding language ownership.
- Documentation and research records remain the source of truth; do not introduce an application framework or convert the corpus into a general-purpose product.

## Quality gates
1. Validate research record schemas and stable IDs through Reaper-owned contracts.
2. Recompute finite arithmetic and reference vectors through Pytyliki; test exactness, overflow and boundary behavior.
3. Make experiments deterministic: version inputs, seeds, parameters, environment metadata and output hashes.
4. Keep mathematical claims linked to assumptions and proof obligations; tests never replace proof for unrestricted statements.
5. Verify citations, provenance, source licensing and reproducible experiment instructions.
6. Keep migration fixtures until Reaper/Pytyliki replacements produce equivalent validated outputs.

## Acceptance evidence
For every computational result, record the bounded domain, exact input fixture, implementation/toolchain version, output digest and test command. A successful finite enumeration is evidence only for its enumerated domain.
