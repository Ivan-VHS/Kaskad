# 08 · Вычислительные свидетельства и реализация


## Назначение и границы

 > Cascade Edition 1.0.0 · Вычислительный слой, не заменяющий доказательства.

## Инженерная прослеживаемость

- [Карта прослеживаемости математики, вычислений и реализации](IMPLEMENTATION_TRACEABILITY.md)
- [Инженерное управление вычислительным слоем](ENGINEERING_GOVERNANCE_V1.md)
- [Инженерные ADR](adr/README.md)

## Инженерная прослеживаемость

- [Карта прослеживаемости математики, вычислений и реализации](IMPLEMENTATION_TRACEABILITY.md) — канонические источники, legacy/reference-код, векторы и тесты.
- [Инженерное управление вычислительным слоем](ENGINEERING_GOVERNANCE_V1.md) — SSOT, воспроизводимость, file hygiene, CI и release policy.
- [Инженерные ADR](adr/README.md) — математика как источник истины, разграничение proof/computation и Reaper/Pytyliki migration boundary.

- [Эталонная реализация](../REFERENCE_IMPLEMENTATION.md) — границы API и версии пакета.
- [Эталонные векторы](../K3_REFERENCE_VECTORS.json) и [JSON Schema](../../schemas/k3-reference-vectors.v1.schema.json).
- [Вычислительная архитектура](../COMPUTATIONAL_RESEARCH_ARCHITECTURE.md).
- [Экспериментальный протокол](../EXPERIMENTAL_EMPIRICAL_METHOD.md).
- [Реальный статус реализации](../DEVELOPMENT_STATUS.md).
- [Исходный код](../../src/kaskad_k3/), [тесты](../../tests/), [скрипты](../../scripts/), [CI](../../.github/workflows/).

Ожидаемое значение, фактический запуск, эксперимент, benchmark и доказательство — разные статусы.

## Неопределённость и пространство решений

- [Методы вычислений с неопределённостью и анализа решений](UNCERTAINTY_AND_DECISION_METHODS_V1.md) — интервалы и распределения, распространение ошибок, чувствительность, Pareto, бюджет точности, provenance и эпистемические границы.
- [Конверт вычислительного свидетельства v1](../../schemas/computational-evidence-envelope.v1.schema.json) и [иллюстративный пример](computational-evidence.example.v1.json) — машиночитаемые поля результата; пример не является выполненным экспериментом.
