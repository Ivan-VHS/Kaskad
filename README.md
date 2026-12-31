# Kaskad: Vyunenko Theory K3 Research Corpus

> **Shared style canon:** [Ivan-VHS / Infernal Systems](IVAN_VHS_STYLE_MANIFESTO.md) · [AI context](SYSTEM_CONTEXT.prompt)


> A mathematical research repository and exact reference implementation for finite base-1000 cascade numbers, their algebraic operations and related computational models.

**English** · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Research subject

Kaskad develops and documents the Vyunenko Theory K3. Its base positional object is a finite sequence of integer coefficients over the radix:

$$
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
$$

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

## Native components

The repository also contains CMake-based native components. Requirements: CMake 3.16 or newer and C/C++ toolchains suitable for the configured targets.

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## Documentation and citations

- [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Minkowski Factory — applied spacetime model v1](docs/07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md)
- [Minkowski Factory v2 — incomplete metric completion](docs/07-applied-models/MINKOWSKI_FACTORY_COMPLETION_V2.md)
- [Documentation index](docs/README.md)
- [Citation metadata](CITATION.cff) and [BibTeX](CITATION.bib)
- [Authorship and provenance](AUTHORS.md)

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE). Preserve the distinction between original research, established mathematical results, cited material and computational illustrations.
