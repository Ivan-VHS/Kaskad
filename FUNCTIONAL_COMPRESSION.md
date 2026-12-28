# Functional Compression Contract — Kaskad

**Target:** Kaskad exact finite K3 research workbench  
**Status:** Target architecture added; source-code migration remains gated on caller/dependency audit and parity tests.

Свести исследовательские действия к четырём стадиям, сохранив одну каноническую запись определения/утверждения и строгую границу между конечным вычислением и доказательством общего тезиса.

## Four public orchestration mechanisms

| Mechanism | Responsibility | Existing operation families absorbed |
|---|---|---|
| `resolve` | Нормализовать обозначения, аксиомы, предположения, claim IDs и конечные входные наборы; проверять домен и арифметическую модель. | notation parsing, claim lookup, assumption validation, finite-domain/input validation |
| `plan` | Построить DAG зависимостей, вычислительный envelope, порядок конечного перебора и proof obligations. | claim dependency graph, finite enumeration planning, proof-obligation assembly, reproducibility planning |
| `execute` | Выполнить точную конечную арифметику, перебор, поиск контрпримеров и выбранные воспроизводимые вычисления. | finite arithmetic, enumeration, reference-vector computation, counterexample search, native C11 adapters |
| `commit` | Сохранить результат с алгоритмом, областью, точностью, revision и воспроизведением; не повышать статус conjecture до theorem. | claim evidence append, result serialization, reproducibility receipt, publication projection |

## Implementation owners

- `docs/VYUNENKO_THEORY.md`
- `docs/K3_CLAIM_REGISTRY.json`
- `schemas/`
- `src/kaskad_k3/`
- `docs/K3_CLAIM_DEPENDENCY_GRAPH.v1.json`
- `formal/`
- `native/research_search/`
- `native/k3/`
- `tests/`
- `docs/03-proofs-and-theorems/`
- `book/`
- `site/`

## Non-negotiable guards

- Конечный расчёт или тест не является доказательством общего утверждения.
- Статус claim меняется только через прослеживаемое доказательство и review.
- Python/C11/native реализации являются адаптерами одного канонического исследовательского контракта.
- Каждый результат содержит область, алгоритм, arithmetic model, source revision и команду воспроизведения.

## Migration order

1. Inventory exported functions and real call sites; separate wrappers, data/config and leaf algorithms.
2. Move repeated formats, presets, thresholds, units and profiles into typed registries.
3. Route public operations through the four mechanisms while retaining specialized handlers.
4. Add parity tests for normal, boundary, failure, determinism and compatibility cases.
5. Delete a duplicate public implementation only after proving it has no remaining callers and CI passes.

**Important:** This contract does not claim the source-code migration is already complete. Existing implementation files remain untouched in this first commit.
