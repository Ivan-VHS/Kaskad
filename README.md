![Kaskad — математический исследовательский корпус](assets/kaskad-jade-brand.svg)

# Kaskad

**Mathematics with every assumption in view.**

Kaskad — версионируемый математический исследовательский корпус для математиков, независимых исследователей, специалистов по формальным методам и научных редакторов. Здесь определения, аксиомы, гипотезы, теоремы, доказательства, контрпримеры и вычислительные свидетельства связаны прослеживаемыми зависимостями — с сохранением точных предпосылок и статуса каждого утверждения.

**Главная ценность:** читатель может понять не только что утверждается, но и на каких условиях, на основании каких источников и с какими ограничениями.

**Фирменный исследовательский цикл:** `Утверждение → Свидетельства → Границы → Пересмотр`

- Прослеживайте каждое утверждение до определений, предпосылок, зависимостей и версии источника.
- Различайте математическое доказательство, гипотезу, конечную проверку, вычислительное наблюдение и численную оценку.
- Сохраняйте контрпримеры и открытые обязательства доказательства как часть исследовательского результата.

[Карта исследований](docs/INDEX.md) · [Реестр утверждений](docs/K3_CLAIM_REGISTRY.json) · [Бренд и научная коммуникация](docs/BRAND_POSITIONING_V1.md)

**Signature workflow:** `Claim → Evidence → Boundary`

---

## От идеи — к математической структуре

- **Каноническое ядро K3.** Позиционная система с основанием 1000, каноническими коэффициентами, точным синтаксисом, арифметикой и явно заданной семантикой.
- **Теория Вьюненко.** Основной исследовательский корпус с определениями, формулами, областями применимости, классическими соответствиями и открытыми вопросами.
- **Самостоятельные исследовательские программы.** «Море Гаусса», K3-Ω, CV-1 и другие направления не объединяются в одну аксиоматику без явного математического отображения.
- **K3-ETM-25 и 114-этапный цикл.** [25 формальных карточек](docs/K3_25_EXTENDED_THEORETICAL_MODELS.md) · [математический аудит](docs/K3_25_EXTENDED_MODELS_MATHEMATICAL_AUDIT.md) · [114 этапов и статус](docs/K3_25_EXTENDED_MODELS_114_STAGE_EXECUTION.md) · [Conformance Suite](docs/K3_25_EXTENDED_MODELS_CONFORMANCE.md).
- **Реестры утверждений и зависимостей.** Определения, теоремы, гипотезы, доказательства, контрпримеры и прикладные модели имеют отдельные идентификаторы и статусы.
- **Научная проверка.** Области определения, типы, размерности, предпосылки, зависимости и контрпримеры являются частью формулировки, а не поздними примечаниями.
- **Классические соответствия.** Сопоставления фиксируют, где конструкция совпадает с известным результатом, является его специализацией или вводит отдельное определение.
- **Вычислительные свидетельства.** Эталонные векторы, конечные проверки и воспроизводимые эксперименты подтверждают только явно проверенные случаи.
- **Математическая библиотека.** Редакционные тома ссылаются на канонические документы и не создают конкурирующую версию теории.

[English](README.md) · [Русский](README.ru.md) · [Українська](README.uk.md) · [简体中文](README.zh-CN.md)

---

## From an idea to mathematical structure

- **The theoretical core.** Canonical definitions, formulas, axiomatic foundations and structural constructions of K3 are organized as a connected mathematical system.
- **V'yunenko Theory.** The central research corpus brings together formulas, domains of applicability, classical correspondences and open questions.
- **Independent research programs.** Gauss Sea develops a separate axiomatics of event space, memory, topology and dynamics; it is not folded into K3.
- **Claim registry.** Definitions, written proofs, open conjectures, counterexamples and applied models have distinct, explicit states.
- **Verification architecture.** Objects, types, dimensions, domains, dependencies, assumptions and counterexamples are treated as part of a mathematical claim—not as footnotes added after the formula.
- **Classical crosswalks.** Dedicated comparisons identify where a construction matches established mathematics, where it is a specialization, and where it introduces a new definition.
- **Computational evidence.** Reference vectors, tests, finite checks and a supporting implementation make specific operations reproducible.
- **Mathematical library.** The editorial layer turns canonical sources into book volumes without creating a competing version of the theory.

## Rigor is part of the design

Kaskad distinguishes a mathematical proof, a written proof draft, independent review, a finite computational experiment and a software test. A passing test is not called a theorem; an open conjecture is not disguised as a result; a counterexample is not removed to make the picture look cleaner. Status belongs to a specific claim and its assumptions.

This discipline makes the corpus useful to theorists, mathematicians, developers, educators and researchers who need to understand exactly what is being asserted—and on what grounds.

## A mathematical model of repository functionality

KASKAD-RFM describes Kaskad through twenty functional coordinates: typed capabilities, dependencies, resource constraints, implementation states and a multidimensional completeness vector. All coordinates are currently PARTIAL; the parametric profile is UNASSESSED. This does not claim unverified functionality.

[Mathematical specification](docs/REPOSITORY_FUNCTIONAL_MATHEMATICS.md) · [Machine-readable model](docs/REPOSITORY_FUNCTIONAL_MODEL.v1.json) · [JSON Schema](schemas/kaskad-repository-functional-model.v1.schema.json)

## Begin the research

Start with the [mathematical materials map](docs/INDEX.md), then explore [V'yunenko Theory](docs/VYUNENKO_THEORY.md), [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md), the [claim registry](docs/K3_CLAIM_REGISTRY.json) and [counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md).

For the independent research program, see [Gauss Sea Theory](docs/GAUSS_SEA_THEORY.md). For comparisons with established results, use the [classical mathematics crosswalk](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md). Research procedures and the broader architecture are collected in the [documentation index](docs/README.md).

## Computational reproducibility

The existing `src/kaskad_k3/` package and Python tests are retained legacy/bootstrap reference material. Under the repository agreement, new executable support logic belongs in Reaper or Pytyliki; do not add Python or JavaScript validators, generators, tests, build logic or runtime dependencies. Existing tools may be retired only after a Reaper/Pytyliki replacement demonstrates equivalent validated output and preserves IDs, links, dependencies and provenance. The command below runs the existing compatibility suite only; it is not evidence of migration completion, production parity or mathematical proof.

Run this legacy compatibility suite from the project root:

Средний ноль в **50k0k7** занимает отдельную позицию. Если его удалить, получится другое число: **50k7 = 50 007**. Поэтому нули и разделители нельзя удалять или переставлять без точного правила и доказательства сохранения нужного свойства.

## Три основных определения

## Нормативные и проверочные материалы

- [Нормативный стандарт научной документации — Cascade Edition 1.0.0](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Устав Института Kaskad](docs/KASKAD_INSTITUTE_CHARTER.md)
- [Эталонные векторы K3](docs/K3_REFERENCE_VECTORS.json)
- [Исходные каскадные формулы K3](docs/K3_ORIGINAL_CASCADE_FORMULAS.md)
- [Бипраймовая геометрия и закон переноса](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md)
- [Архитектура репозитория](docs/REPOSITORY_ARCHITECTURE.md)
- [JSON Schema эталонных векторов](schemas/k3-reference-vectors.v1.schema.json)
- [Математический глоссарий](docs/MATHEMATICAL_GLOSSARY.md)
- [План реализации научного качества](docs/SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md)
- [Журнал исправлений и errata](docs/ERRATA.md)

## Нормативные и проверочные материалы

- [Нормативный стандарт научной документации — Cascade Edition 1.0.0](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)
- [Устав Института Kaskad](docs/KASKAD_INSTITUTE_CHARTER.md)
- [Эталонные векторы K3](docs/K3_REFERENCE_VECTORS.json)
- [Исходные каскадные формулы K3](docs/K3_ORIGINAL_CASCADE_FORMULAS.md)
- [Бипраймовая геометрия и закон переноса](docs/K3_BIPRIME_GEOMETRY_AND_CARRY_LAW.md)
- [Архитектура репозитория](docs/REPOSITORY_ARCHITECTURE.md)
- [JSON Schema эталонных векторов](schemas/k3-reference-vectors.v1.schema.json)
- [Математический глоссарий](docs/MATHEMATICAL_GLOSSARY.md)
- [План реализации научного качества](docs/SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md)
- [Журнал исправлений и errata](docs/ERRATA.md)

## Границы проекта и политика реализации

Kaskad — постоянный математический исследовательский корпус. Это не операционная система, язык программирования, IDE, приложение или универсальный программный продукт. Связи с DAK, Reaper, Pytyliki, OPlague и VentuSample являются только явно типизированными математическими соответствиями: они не означают общей кодовой базы, технической интеграции или переноса ответственности между репозиториями.

Исполняемые инструменты здесь факультативны и служат точным вычислениям, конечной проверке, воспроизводимому эксперименту или формальной математике. Для собственного исходного кода, тестов, генераторов, валидаторов, сборки и обязательных инструментов Kaskad разрешены только **Reaper** и **Pytyliki**: Reaper отвечает за каноническую математическую семантику, Pytyliki — за нативную проверочную инфраструктуру и системные инструменты. Python, JavaScript и TypeScript не входят в допустимую реализацию Kaskad.

**Миграция ещё не завершена.** Зафиксированный базовый инвентарь политики перечисляет 27 legacy-файлов (12 Python и 15 JavaScript) вместе с зависимой настройкой runtime/CI. Это учёт исходного состояния, а не заявление об уже выполненном переносе. Удалять legacy-реализацию можно только после семантического и доказательного паритета, независимой проверки, переноса CI и воспроизводимости на чистом checkout. Старые Python/JavaScript-скрипты не следует считать целевым или нативным рабочим процессом.

Нормативные источники: [контракт проекта](project-contract.json), [математический quality-контракт](quality-mathematics.json), [вычислительный quality-контракт](quality-computation.json), [политика нативных языков](docs/NATIVE_LANGUAGE_POLICY.md), [статус разработки](docs/DEVELOPMENT_STATUS.md), [архитектура репозитория](docs/REPOSITORY_ARCHITECTURE.md) и [профиль структуры](docs/REPOSITORY_STRUCTURE_PROFILE.md).

## Вычислительная воспроизводимость

Ниже приведён маршрут по математическому корпусу. Это навигация от оснований к приложениям, а не утверждение, что каждая теория обязана проходить все ступени в одинаковом порядке.

| Часть | Что искать | Канонический маршрут |
|---|---|---|
| **I. Введение и мотивация** | Цели, предмет и границы проекта | Этот README · [область и статус](docs/status-and-scope.md) |
| **II. Главная формула** | Позиционное основание K3 | [Теория Вьюненко](docs/VYUNENKO_THEORY.md) |
| **III. Карта теории** | Разделы, дисциплины и связи | [Индекс документов](docs/INDEX.md) |
| **IV. Основания и аксиомы** | Постулаты, предпосылки и типы объектов | [01 · Основания](docs/01-foundations/README.md) |
| **V. Определения и язык** | Термины, обозначения и синтаксис | [Математический словарь](docs/MATHEMATICAL_GLOSSARY.md) · [синтаксис K3](docs/K3_CANONICAL_SYNTAX.md) |
| **VI. Пространства и объекты** | Области, структуры и носители | [Каноническая теория](docs/VYUNENKO_THEORY.md) · [Море Гаусса](docs/GAUSS_SEA_THEORY.md) |
| **VII. Операторы и законы** | Операции, композиции, инварианты | [02 · Ядро](docs/02-core-theory/README.md) · [Глава II](docs/CHAPTER_II_CASCADE_BALANCE.md) |
| **VIII. Теоремы и утверждения** | Формулировки, условия и claim ID | [03 · Доказательства](docs/03-proofs-and-theorems/README.md) · [реестр K3](docs/K3_CLAIM_REGISTRY.json) |
| **IX. Доказательства и контрпримеры** | Логические переходы и границы применимости | [Контрпримеры](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md) · [K3-THM-006](docs/VYUNENKO_ZERO_INTEGER_THEOREM.md) |
| **X. Алгоритмы и реализация** | Нативная политика, перенос вычислительного ядра, валидаторов и контрактов | [Политика Reaper/Pytyliki](docs/NATIVE_LANGUAGE_POLICY.md) · [текущие исходники и скрипты (миграция не завершена)](src/kaskad_k3/) |
| **XI. Вычисления и эксперименты** | Контрольные векторы и воспроизводимые проверки | [08 · Вычислительные свидетельства](docs/08-computational-evidence/README.md) · [экспериментальный метод](docs/EXPERIMENTAL_EMPIRICAL_METHOD.md) |
| **XII. Прикладные модели** | Ограниченные переносы в соседние предметные области | [07 · Прикладные модели](docs/07-applied-models/README.md) |
| **XIII. Независимые направления** | Теории с отдельными объектами и областями | [Море Гаусса](docs/GAUSS_SEA_THEORY.md) · [CV-1](docs/CHUMNY_VERDICT_THEORY.md) · [K3-Ω](docs/VYUNENKO_OMEGA_FORMAL_SYSTEM.md) |
| **XIV. Классические сопряжения** | Точные отображения, аналоги и библиография | [Классические соответствия](docs/CLASSICAL_MATHEMATICS_CROSSWALK.md) · [Лейбниц × Kaskad](docs/LEIBNIZ_KASKAD_MATHEMATICAL_SYNTHESIS.md) · [Коняев × Kaskad](docs/KASKAD_KONYAEV_MATHEMATICAL_SYNTHESIS.md) |
| **XV. Статусы и научная проверка** | Что доказано, ожидает проверки или остаётся открытым | [Научный шлюз](docs/SCIENTIFIC_REVIEW_GATE.md) · [путь зрелости утверждения](docs/RESEARCH_MATURITY_AND_RECOGNITION_PATH.md) |
| **XVI. Открытые проблемы** | Гипотезы, ограничения и нерешённые вопросы | [06 · Открытые задачи](docs/06-open-problems/README.md) |
| **XVII. Дорожная карта** | План исследования и критерии завершения | [Конструктивная программа](docs/CONSTRUCTIVE_RESEARCH_ROADMAP.md) · [общая дорожная карта](docs/roadmap.md) |
| **XVIII. Формулы и обозначения** | Поиск символов, операторов и терминов | [Словарь](docs/MATHEMATICAL_GLOSSARY.md) · [теория K3](docs/VYUNENKO_THEORY.md) |
| **XIX. Файлы и архитектура** | Каталоги, схемы, источники истины и код | [Архитектура репозитория](docs/REPOSITORY_ARCHITECTURE.md) · [профиль структуры](docs/REPOSITORY_STRUCTURE_PROFILE.md) |
| **XX. Граф зависимостей и книги** | Происхождение утверждений и редакции томов | [Граф K3](docs/K3_CLAIM_DEPENDENCY_GRAPH.v1.json) · [Библиотека Kaskad](book/README.md) |

## Научная карта и граф зависимостей

В математическом корпусе одновременно существуют несколько типов связей: логические зависимости внутри теории, межтеоретические отображения, библиографические соответствия и организационные связи с общей инфраструктурой. Их нельзя обозначать одной неразличимой стрелкой.

Граф K3 строится из машиночитаемого реестра утверждений: **113 узлов и 140 направленных рёбер** в текущем опубликованном срезе. Ниже — небольшой иллюстративный фрагмент, а не замена полного графа.

~~~mermaid
flowchart TD
    D1["K3-DEF-001<br/>Основание B = 1000"] --> D2["K3-DEF-002<br/>Позиционный профиль"]
    D1 --> T2["K3-THM-002<br/>Нормализация переносов"]
    D2 --> T1["K3-THM-001<br/>Каноническое представление"]
    D1 --> T1
    T3["K3-THM-003<br/>CRT-разложение"] --> T4["K3-THM-004<br/>Пополнение"]
~~~

Computational checks support only the cases and domains actually examined. They complement mathematical proof; they do not replace it.

## A research and editorial library

Kaskad brings together registries, dependency graphs, data schemas, research materials and a book-production layer. Canonical mathematics remains in its primary source documents; indexes and editorial editions point back to those sources instead of introducing competing formulations.

- [Complete materials index](docs/INDEX.md)
- [K3 scientific consolidation](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Formal epistemics and proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Reciprocal strengthening program](docs/KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [Mathematical library](book/README.md)
- [Authorship and attribution](docs/ATTRIBUTION_AND_RIGHTS.md)

## The Kaskad principle

Precision in foundations. Coherence in research. Honesty in proof. Reproducibility in computation.

Before proposing changes, read [CONTRIBUTING.md](CONTRIBUTING.md). Authorship, citation and third-party materials are governed by the [attribution policy](docs/ATTRIBUTION_AND_RIGHTS.md). The corpus is distributed under the [Apache-2.0 License](LICENSE).

Перед изменениями прочитайте [CONTRIBUTING.md](CONTRIBUTING.md). Авторство, цитирование и сторонние материалы регулируются [политикой атрибуции](docs/ATTRIBUTION_AND_RIGHTS.md). Корпус распространяется по [Apache-2.0](LICENSE).

**Kaskad © 2026 Ivan-VHS**

