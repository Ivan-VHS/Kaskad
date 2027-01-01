# Kaskad — Vyunenko Theory K3 Research Corpus

> A mathematical research repository and reference implementation for finite base-1000 cascade numbers, their arithmetic, and related computational models.

[English (US)](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

Kaskad organizes the Vyunenko Theory K3 research program into definitions, formal claims, proof obligations, reference code, and reproducible experiments. It is intended for readers who want to inspect the mathematical model and the exact computational behavior side by side.

## Unified Cascade Theory — KASKAD-UCT

Kaskad is organized around **Unified Cascade Theory (KASKAD-UCT)**: a typed metatheory that connects independently defined mathematical theories through explicit, evidence-bearing bridges. It unifies the corpus without forcing different domains into one artificial axiom system.

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Machine-readable theory registry](docs/KASKAD_UNIFIED_THEORY_REGISTRY.v1.json)
- [Architecture diagram](assets/kaskad-uct-architecture.svg)
- [Mathematical Library — Volume 2](book/edition.v2.json)

The foundational numerical theory remains [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md). Definitions, proofs, finite tests, empirical evidence and implementation status remain separate.


## Research subject

The base positional object is a finite sequence of integer coefficients over radix 1000:

$
B = 1000 = 10^3,\quad N = \sum_{i=0}^{m} a_i B^i
$

The symbol `k` separates adjacent thousand-based positional groups. It is a group separator, not a multiplication sign.

## What the repository contains

- A structured research corpus with definitions, assumptions, claims, and proof obligations.
- Exact finite arithmetic and a Python reference implementation.
- Algebraic, number-theoretic, combinatorial, probabilistic, and topological extensions.
- Native C11/C++ components and research workbench tools.
- Reproducible computational experiments, tests, examples, and citation metadata.

## Evidence and mathematical status

Kaskad keeps distinct categories distinct: definitions, conjectures, proposed statements, proofs, reviewed results, and computational evidence. A passing test or a finite computation supports only the tested domain; it does not prove an unrestricted theorem. Each research claim should be evaluated from its assumptions and proof material.

## Quick start

Requirements: Python 3.11 or newer.

```bash
python -m pip install -e ".[test]"
python -m pytest
```

The repository also contains CMake-based native components. For configured native targets, use CMake 3.16+ and a compatible C/C++ toolchain:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Research and citation guide

- [Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Applied Minkowski Factory model](docs/07-applied-models/MINKOWSKI_FACTORY_MODEL_V1.md)
- [Documentation index](docs/README.md)
- [Citation metadata](CITATION.cff) · [BibTeX](CITATION.bib)
- [Authorship and provenance](AUTHORS.md)

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE). Preserve the distinction between original research, established mathematical results, cited material, and computational illustrations.

## Search terms

Vyunenko Theory K3 · base-1000 number system · finite cascade numbers · exact arithmetic · positional numeral systems · mathematical research corpus · Python reference implementation · C11 computational mathematics
