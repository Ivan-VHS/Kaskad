<a id="top"></a>

# Kaskad — positional numeral system with base 1000

**Kaskad** is a mathematical research project. Its main track, **Vyunenko Theory K3**, studies how integers can be written in groups of three decimal digits and what mathematical properties those representations have.

The goal of K3 is to define this notation precisely, describe operations on it, and examine its properties without treating computation as proof.

**Start here:** [main document — Vyunenko Theory K3](docs/VYUNENKO_THEORY.md) · [complete document map](docs/INDEX.md)

| What to know first | Current state |
|---|---|
| Project status | Research is ongoing. The finite positional core of K3 is defined; extensions have different levels of maturity. |
| Intended readers | Students, teachers, mathematicians, and developers interested in numeral systems, number theory, and exact arithmetic. |
| Original language | Russian. Short README editions are available in [English](README.en.md), [Ukrainian](README.uk.md), and [Chinese](README.zh-CN.md). |
| Theory translation | The main K3 theory document is currently maintained in Russian. See the [language register](docs/LANGUAGE_REGISTER.md) for translation status. |

## K3 in one minute

In ordinary decimal notation, the number 50,000,007 is written as **50 000 007**. K3 can write it in groups of three digits:

**50k0k7**

Here, **k** separates groups. It does not mean multiplication and is not itself a number.

| Notation | Groups, most significant first | Value |
|---|---:|---:|
| **7** | (7) | 7 |
| **1k** | (1, 0) | 1,000 |
| **50k0k7** | (50, 0, 7) | 50,000,007 |
| **50k7** | (50, 7) | 50,007 |
| **50k0k** | (50, 0, 0) | 50,000,000 |

The middle zero in **50k0k7** occupies its own position. Removing it changes the number: **50k7 = 50,007**. Zeros and separators must not be deleted or moved without a precise rule and a proof that the relevant property is preserved.

## Three key definitions

**1. Radix.** K3 uses the fixed radix

The legacy reference package, historical tests and reference vectors support bounded checks of specific operations. The previous Python test command is intentionally not documented as a supported workflow. A native Reaper/Pytyliki verification path remains part of the unfinished migration; no native test command is claimed until semantic, evidence and CI parity has been demonstrated.

On Windows PowerShell:

~~~powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
~~~

The tests check specific cases for parsing and formatting, coefficient evaluation, normalization, arithmetic, division, divisibility, serialization, and reference vectors. They do not prove general theorems or verify every mathematical extension.

Check CI for the exact commit in [GitHub Actions](https://github.com/Ivan-VHS/Kaskad/actions). For the source main revision **eac38c147001ea554b3afdad2e659000ef1404e6**, GitHub returned no status-check records when this edition was prepared. This README therefore does not claim that the current main has passed CI.

## Project scope and native implementation

Kaskad is a mathematical research repository—not an operating system, programming language, IDE, application or general-purpose software product. References to DAK, Reaper, Pytyliki, OPlague and VentuSample describe explicitly scoped mathematical correspondences only; they do not imply shared code or product integration.

Kaskad-owned implementation logic is restricted to **Reaper** and **Pytyliki**. Reaper owns canonical mathematical semantics; Pytyliki supports native verification and systems tooling. Python, JavaScript and TypeScript are not permitted for Kaskad-owned source, tests, generators, validators, build logic or mandatory tools.

**Migration is not complete.** The recorded baseline inventory lists 27 legacy source files (12 Python and 15 JavaScript), plus dependent runtime and CI wiring. Legacy files must not be described as migrated or removed until semantic and evidence parity, independent verification, CI migration and clean-checkout reproducibility are proven.

See the [project contract](project-contract.json), [mathematics quality contract](quality-mathematics.json), [computation quality contract](quality-computation.json), [native language policy](docs/NATIVE_LANGUAGE_POLICY.md), [development status](docs/DEVELOPMENT_STATUS.md) and [repository architecture](docs/REPOSITORY_ARCHITECTURE.md).

## Current evidence snapshot

The K3 registry contains **113 claims** and its dependency graph contains **113 nodes and 140 directed edges**. These counts do not represent the number of proved theorems. The registry does not currently record independent mathematical review for its proof claims.

As of 2 December 2026, the latest observed **main** revision was **5f0c515cfd611eceec9f3250076e3605430894c9**. GitHub returned no combined status checks for that commit, so CI for that revision is **not verified**. An empty status list is neither a pass nor a failure.

## The Kaskad principle

- **Author of the corpus and Vyunenko Theory K3:** [Ivan-VHS](https://github.com/Ivan-VHS). Roles, provenance, and authorship limits are described in [AUTHORS.md](AUTHORS.md) and the [attribution document](docs/ATTRIBUTION_AND_RIGHTS.md).
- **How to cite:** [CITATION.cff](CITATION.cff) and [CITATION.bib](CITATION.bib). No DOI or arXiv identifier has been assigned.
- **License:** the repository root declares Apache-2.0. No separate README-only text license is declared; third-party materials retain their own terms.
- **How to suggest a correction:** [CONTRIBUTING.md](CONTRIBUTING.md) or [GitHub Issues](https://github.com/Ivan-VHS/Kaskad/issues).
- **Record of confirmed errors:** [ERRATA](docs/ERRATA.md).

**Preparation transparency:** this README edition was prepared with AI assistance from repository documents. No independent review of this editorial edition is recorded. Mathematical definitions and statuses link to their primary sources. This is a documentation update, not a new mathematical result.

---

[Back to the top](#top)