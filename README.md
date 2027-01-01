<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />

# Kaskad — Vyunenko Theory K3 Research Corpus

**Finite base-1000 cascade arithmetic, formal claims and reproducible computational models.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-mathematics-171717?style=for-the-badge" alt="Mathematical research" />
<img src="https://img.shields.io/badge/Core-radix_1000-f0c94a?style=for-the-badge" alt="Radix 1000" />
<img src="https://img.shields.io/badge/Methods-proofs%20%7C%20code%20%7C%20evidence-171717?style=for-the-badge" alt="Proofs code evidence" />
<img src="https://img.shields.io/badge/README-4_languages-f0c94a?style=for-the-badge" alt="Four languages" />
</div>

Kaskad organizes the Vyunenko Theory K3 research program into definitions, formal claims, proof obligations, reference implementations and reproducible experiments. The repository keeps the mathematical model and its computational behavior inspectable side by side.

## Unified Cascade Theory — KASKAD-UCT

KASKAD-UCT is a typed metatheory for connecting independently defined mathematical theories through explicit, evidence-bearing bridges. It unifies the research corpus without forcing distinct domains into one artificial axiom system.

- **Foundations:** finite base-1000 cascade numbers and their arithmetic.
- **Formal structure:** definitions, assumptions, theorems, proof obligations and open problems.
- **Computational evidence:** reference code, exact finite tests and reproducible experiments.
- **Theory bridges:** typed links between separate mathematical domains.
- **Research library:** versioned manuscripts, registries and machine-readable metadata.

## Research object

For radix B = 1000, a finite cascade number is represented as:

`N = Σ(aᵢ × 1000ⁱ)`

The symbol **k** separates adjacent thousand-based positional groups; it is a group separator, not a multiplication sign.

## Workflow

Formulate a definition → state assumptions → record a claim → identify proof obligations → test finite cases → publish evidence and status.

<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research site screenshot" width="100%" />

## Quick start

Requirements: the Reaper CLI/runtime for `.rpr` research modules; CMake and a native compiler are optional for native compute providers.

```bash
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

Native components can be configured separately with CMake 3.16+ and a compatible C/C++ toolchain:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Evidence discipline

Definitions, formal proofs, finite computational tests and empirical evidence are different kinds of support. A passing finite test does not establish a general theorem; claims remain linked to their current proof status and open obligations.

## Documentation

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Machine-readable theory registry](docs/KASKAD_UNIFIED_THEORY_REGISTRY.v1.json)
- [Foundational Vyunenko Theory K3](docs/VYUNENKO_THEORY.md)
- [Applied models](docs/07-applied-models/)
- [Documentation index](docs/README.md)
- [Citation metadata](CITATION.cff)
- [Authorship and provenance](AUTHORS.md)


Formal claims, assumptions, proof obligations and experiment semantics remain source-controlled in Reaper; native kernels may accelerate bounded calculations but cannot redefine the theory.

## Reaper-first architecture

Reaper (`.rpr`) is the canonical language for this repository's application logic, domain rules, workflow orchestration, validation, tests and developer tools. Native components are retained only for the documented platform, ABI, hardware, rendering, media or real-time boundaries. Python is not an accepted target dependency for shipped runtime or first-party tooling; remaining legacy paths are migration work and must be replaced behavior-first with parity evidence. See [Reaper-first architecture](docs/REAPER_FIRST_ARCHITECTURE_V1.md).

## Maintainer

[ Ivan-VHS ](https://github.com/Ivan-VHS) · [License](LICENSE)

<!-- REPO_LAYOUT_START -->
## Repository Structure

| Path | Description |
| :--- | :--- |
| `src/` | Source code, core runtime, modules, apps, and platform components (25 moved) |
| `tests/` | Tests, conformance suites, benchmarks, audits, and verification evidence (1 moved) |
| `docs/` | Documentation, translations, architecture specs, sites, and licenses (52 moved) |
| `scripts/` | Build manifests, automation scripts, packaging, deploy, and release tooling (11 moved) |
| `config/` | Configuration files, dotfiles, contracts, schemas, policies, assets, and layout map (`config/LAYOUT_MAP.json`) (49 moved) |
| `.github/` | GitHub Actions workflows and repository automation |

> Full path mapping from the previous layout is recorded in [`config/LAYOUT_MAP.json`](config/LAYOUT_MAP.json).
<!-- REPO_LAYOUT_END -->
