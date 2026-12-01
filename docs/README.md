# Kaskad — карта математической документации

> **Редакционная редакция · 2026-11-29:** карта дополнена первичным доказательством K3-THM-006; исходное авторство, Apache-2.0 и математические ссылки сохранены.

## Каноническое ядро K3

- [Теория Вьюненко — фундаментальная математическая теория K3](VYUNENKO_THEORY.md)
- [Теорема Вьюненко о выделенном нуле и знаковом разбиении](VYUNENKO_ZERO_INTEGER_THEOREM.md) — K3-THM-006, знаковое расширение и единственность нулевой записи.
- [Структурная семантика и упорядоченные суммы](K3_STRUCTURAL_SEMANTICS_AND_ORDERED_SUMS.md)
- [Глава II — каскадный баланс и инварианты](CHAPTER_II_CASCADE_BALANCE.md)
- [Канонический синтаксис K3](K3_CANONICAL_SYNTAX.md)
- [Тензорная модель сумм и инварианты перестановок](K3_TENSOR_SUM_AND_PERMUTATION_INVARIANTS.md)
- [Кросс-репозиторный математический синтез K3-X](CROSS_REPOSITORY_MATHEMATICAL_SYNTHESIS_K3X.md)
- [Классическая математика и терминология](CLASSICAL_MATHEMATICS_CROSSWALK.md)

## Исследовательская программа

- [Научный стандарт математической документации](SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md) — обязательные правила доказательств, предпосылок, нотации и статусов.
- [NTSR / КНФ-20](https://github.com/Ivan-VHS/DAK/blob/main/docs/SCIENTIFIC_CORPUS_REVISION_STANDARD_V1.md) — двадцатистадийная ревизия полного корпуса и семантическая консолидация (зависит от слияния DAK #282).

- [Конструктивная исследовательская программа](CONSTRUCTIVE_RESEARCH_ROADMAP.md)
- [Правила разработки математической теории](THEORY_DEVELOPMENT_RULES.md)
- [Программа взаимного усиления и полной сквозной проверки](KASKAD_RECIPROCAL_STRENGTHENING_PROGRAM.md)
- [Справочник математических оснований](MATHEMATICAL_FOUNDATIONS_REFERENCE.md)
- [Научная ориентация и исследовательские направления](SWISS_RESEARCH_ALIGNMENT.md)

## Расширения Теории Вьюненко

- [Программа расширения](VYUNENKO_EXPANSION_PROGRAM.md)
- [Когнитивные функции и типизированные операторы](VYUNENKO_COGNITIVE_FUNCTIONS.md)
- [Комплекторная логика и псевдоосновы](COMPLECTOR_LOGIC_AND_PSEUDOFOUNDATIONS.md)
- [Теория графов Вьюненко](VYUNENKO_GRAPH_THEORY.md)
- [K3-MC5 — пять фундаментальных правил математической космологии](K3_FIVE_FUNDAMENTAL_RULES_MATHEMATICAL_COSMOLOGY.md) — метатеоретический слой, связанный с ТОПК, K3-RZ-WORD и K3-RCR
- [Большие и расширенные числа](VYUNENKO_LARGE_AND_EXTENDED_NUMBERS.md)
- [Гиперкомплексная математика K3](HYPERCOMPLEX_K3_MATHEMATICS.md)
- [Обратный проклятый корень K3-RCR](K3_REVERSE_CURSED_ROOT.md) — дискриминантное стирание левого канала; универсальная гипотеза и визуальная аналогия отделены от доказанных результатов
- [ТОПК — Теория Обратного Проклятого Корня](TOPK_TOTAL_ANNIHILATION_THEORY.md) — типизированная тотальная аннигиляция систем; отдельна от условного K3-RCR и не меняет позиционное ядро K3
- [K3-MC5 — пять фундаментальных правил математической космологии](K3_FIVE_FUNDAMENTAL_RULES_MATHEMATICAL_COSMOLOGY.md) — метатеоретический синтез ТОПК, K3-RZ-WORD, CΩ и K3-RCR
- [Расширяющие и рефракторные принципы](VYUNENKO_EXTENSION_PRINCIPLES.md)

## Самостоятельные математические дисциплины

- [Море Гаусса — фундаментальная теория событийного пространства](GAUSS_SEA_THEORY.md) — самостоятельная аксиоматическая модель событий, геометрии, точечных процессов, памяти, топологии и конденсации. Не входит в аксиоматику K3.
- [Фрейм-ворк-математика KFW](FRAMEWORK_MATHEMATICS.md) — самостоятельная типизированная система фреймов, ворков, воркфреймов, морфизмов, композиций и иерархий; не изменяет аксиоматику K3.
- [KASKAD-RFM — математическая модель функциональности репозитория](REPOSITORY_FUNCTIONAL_MATHEMATICS.md) — формальная модель артефактов, функций, зависимостей, реализации и вектора полноты; аксиоматически отделена от K3 и KFW.
- [Реестр утверждений GS](GAUSS_SEA_CLAIM_REGISTRY.v1.json) и [его JSON Schema](../schemas/gauss-sea-claim-registry.v1.schema.json) — типизированные статусы результатов и открытых обязательств.
- [Валидатор GS](../scripts/validate-gauss-sea.mjs) и [workflow](../.github/workflows/gauss-sea-validation.yml) — автоматическая структурная проверка реестра и графа зависимостей.

## Математическая федерация

- [Основания OPlague](OPLAGUE_MATHEMATICAL_FOUNDATIONS.md)
- [Соответствие OPlague ↔ K3](OPLAGUE_TO_K3_CROSSWALK.md)
- [Математическая основа Pytyliki ↔ K3](PYTYLIKI_TO_K3_MATHEMATICAL_FOUNDATION.md)
- [Модель OPlague K3 v1](OPLAGUE_K3_MODEL.v1.json)
- [Карта Pytyliki ↔ K3](PYTYLIKI_TO_K3_MATHEMATICAL_MAP.v1.json)
- [Схема модели](../schemas/oplage-k3-model.v1.schema.json)

## Вычислительная поддержка

- [Граница миграции Reaper + Pytyliki](REAPER_PYTYLIKI_COMPUTATION_BOUNDARY.md) — перенос только вспомогательных вычислительных инструментов при сохранении математического корпуса, доказательств и обозначений.

## Структурная целостность утверждений

- [Валидатор графа зависимостей K3](../scripts/validate_k3_claim_graph.py) и [CI workflow](../.github/workflows/k3-claim-graph.yml) — проверяют уникальность ID, существование ссылок, отсутствие самозависимостей, повторных рёбер и циклов. Это структурная проверка реестра, а не машинное доказательство теорем.

## Чтение и проверка

- [Каноническая запись KTP-1000](KTP_1000_NOTATION.md)
- [Обзор классических математических соответствий](CLASSICAL_MATHEMATICS_CROSSWALK.md)

**Правило навигации:** этот индекс помогает найти документы, но не является доказательством математического утверждения. Проверяйте определения, условия и доказательства в первичных документах.
