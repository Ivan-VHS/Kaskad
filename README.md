<!-- Kaskad README · English · top-tier repository identity v1 -->
<!-- Kaskad / editorial README identity 2027 -->
<div align="center">
<img src="docs/brand/readme-cover-2027.svg" alt="Kaskad editorial identity cover" width="100%" />
<h1>Kaskad — Vyunenko Theory K3 Research Corpus</h1>
<p><strong>Finite base-1000 cascade arithmetic, formal claims and reproducible computational models.</strong></p>
<p><a href="README.md">English</a> · <a href="README.uk.md">Українська</a> · <a href="README.ru.md">Русский</a> · <a href="README.zh-CN.md">简体中文</a></p>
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
reaper src/reaper/k3_radix_arithmetic.rpr
reaper src/reaper/k3_radix_arithmetic_tests.rpr
```

## Evidence discipline

Definitions, formal proofs, finite computational tests and empirical evidence are distinct kinds of support. A passing finite test does not establish a general theorem. Claims must remain linked to their current proof status and open obligations.

## Architecture ownership

Reaper `.rpr` owns research workflows, validation and reproducible execution. Mathematical definitions, proof records and source manuscripts remain the canonical research content; optional native providers are supporting computation tools.

## Documentation

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](src/reaper/)
- [Tests and computational evidence](src/reaper/k3_radix_arithmetic_tests.rpr)
- [Contributing](docs/CONTRIBUTING.md)
- [License](LICENSE)

## Optional native computation

Optional native providers can be configured separately:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Contributing and license

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](docs/CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>

## Visual identity and evidence

The cover is an editorial identity asset; it is not a mathematical plot or an experimental result. Diagrams explain definitions and relationships, while computational figures must name the implementation, precision, finite domain, parameters and reproducibility seed. A finite computation can falsify a proposed claim or confirm tested cases, but it does not become a general proof merely because the output is repeatable.

---

> 千级成流，循序见理。
