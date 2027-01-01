<!-- Kaskad README · English · top-tier repository identity v1 -->
<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />
<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research site screenshot" width="100%" />

# Kaskad — Vyunenko Theory K3 Research Corpus

**Finite base-1000 cascade arithmetic, formal claims and reproducible computational models.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-Mathematics-171717?style=for-the-badge" alt="Mathematical research corpus" />
<img src="https://img.shields.io/badge/Core-Radix%201000-d4af37?style=for-the-badge" alt="Radix 1000" />
<img src="https://img.shields.io/badge/Method-Proofs%20%7C%20Code%20%7C%20Evidence-171717?style=for-the-badge" alt="Proofs code and evidence" />
</div>

## Overview

Kaskad organizes the Vyunenko Theory K3 research program into definitions, formal claims, proof obligations, reference implementations and reproducible experiments. Its Unified Cascade Theory (KASKAD-UCT) connects independently defined mathematical theories through explicit, evidence-bearing bridges without forcing distinct domains into one artificial axiom system.

## Research capabilities

- Foundations: finite base-1000 cascade numbers and their arithmetic.
- Formal structure: definitions, assumptions, theorems, proof obligations and open problems.
- Computational evidence: reference code, exact finite tests and reproducible experiments.
- Theory bridges: typed links between separate mathematical domains.
- Research library: versioned manuscripts, registries and machine-readable metadata.

## Mathematical object

```text
N = Σ(aᵢ × 1000ⁱ)

The symbol k separates adjacent thousand-based positional groups; it is a group separator, not a multiplication sign.
```

## Research workflow

State a definition → declare assumptions → record a claim → identify proof obligations → test finite cases → publish evidence and current status.

## Quick start

The Reaper CLI/runtime is required for `.rpr` research modules. CMake 3.16+ and a compatible native compiler are optional for native compute providers.

```bash
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

## Evidence discipline

Definitions, formal proofs, finite computational tests and empirical evidence are distinct kinds of support. A passing finite test does not establish a general theorem. Claims must remain linked to their current proof status and open obligations.

## Architecture ownership

Reaper `.rpr` owns research workflows, validation and reproducible execution. Mathematical definitions, proof records and source manuscripts remain the canonical research content; optional native providers are supporting computation tools.

## Documentation

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](reaper/)
- [Tests and computational evidence](tests/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Optional native computation

Optional native providers can be configured separately:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Contributing and license

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>
