# Kaskad: Vyunenko Theory K3 Research Corpus

> **Shared style canon:** [Ivan-VHS / Infernal Systems](IVAN_VHS_STYLE_MANIFESTO.md) · [AI context](SYSTEM_CONTEXT.prompt)


> A mathematical research repository and exact reference implementation for finite base-1000 cascade numbers, their algebraic operations and related computational models.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Research subject

Kaskad develops and documents the Vyunenko Theory K3. Its base positional object is a finite sequence of integer coefficients over the radix:

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

The symbol 'k' separates adjacent thousand-based positional groups. It is a group separator, not a multiplication sign.

## Repository contents

- A formal research corpus with definitions, assumptions, claims and proof obligations.
- Exact finite arithmetic and a Python reference implementation.
- Algebraic, number-theoretic, combinatorial, probabilistic and topological extensions.
- Native C11/C++ components and research workbench tools.
- Reproducible computational experiments, tests, examples and citation metadata.

## Evidence and mathematical status

The repository distinguishes definitions, conjectures, proposed statements, proofs, reviewed results and computational evidence. A passing test or finite calculation supports only the tested domain; it does not by itself prove an unrestricted mathematical theorem. Research claims should be evaluated from their stated assumptions and proof material.

## Quick start

Requirements: Python 3.11 or newer.

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## Kaskad Research Workbench

Launch the native desktop application from a repository checkout:

~~~bash
python -m kaskad_k3.workbench_studio
~~~

Or install the project and use the registered GUI command:

~~~bash
python -m pip install -e .
kaskad-studio
~~~

The Workbench brings three authoritative surfaces into one local application:

- **Arithmetic:** exact K3 operations, canonical output, coefficient decomposition and session history.
- **Research Ledger:** local, hash-chained hypotheses, evidence and sample-assessment records.
- **Claim Registry:** read-only search over `docs/K3_CLAIM_REGISTRY.json`, preserved evidence statuses, dependency-aware review frontier and safe local source-document viewing.

The claim registry remains canonical in the repository; the UI does not create a second editable copy. A packaged launch without a repository checkout asks the user to select a local Kaskad folder. The review frontier is an ordering aid, not a proof checker. Finite computation, tests and CI never promote claims to theorems.


## Native components

The repository also contains CMake-based native components. Requirements: CMake 3.16 or newer and C/C++ toolchains suitable for the configured targets.

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## Documentation and citations

- [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Documentation index](docs/README.md)
- [Citation metadata](CITATION.cff) and [BibTeX](CITATION.bib)
- [Authorship and provenance](AUTHORS.md)

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE). Preserve the distinction between original research, established mathematical results, cited material and computational illustrations.
