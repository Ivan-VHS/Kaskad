# Kaskad: исследовательский корпус теории Вьюненко K3

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проекты портфеля используют общую визуальную оболочку; назначение, технические границы, зрелость и собственная идентичность каждого продукта остаются определяющими.

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проект входит в инженерный портфель с общей визуальной оболочкой; исследовательская идентичность Kaskad, математическая нотация и семантика научных данных сохраняются. [Стандарт портфельного бренда](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проект входит в инженерный портфель с общей визуальной оболочкой; исследовательская идентичность Kaskad, математическая нотация и семантика научных данных сохраняются. [Стандарт портфельного бренда](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

**Математическое исследование позиционной системы K3 с формальными, вычислительными и пояснительными материалами.**

[English](README.md) · [Українська](README.uk.md) · **Русский** · [简体中文](README.zh-CN.md)

## Предмет исследования

Kaskad развивает и документирует теорию Вьюненко K3. Её базовый позиционный объект — конечная последовательность целых коэффициентов с основанием:

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

Символ 'k' разделяет соседние позиционные группы тысяч. Это разделитель групп, а не знак умножения.

## Содержимое репозитория

- Формальный исследовательский корпус с определениями, предположениями, утверждениями и обязательствами по доказательствам.
- Точная конечная арифметика и справочная реализация на Python.
- Алгебраические, теоретико-числовые, комбинаторные, вероятностные и топологические расширения.
- Нативные компоненты C11/C++ и инструменты исследовательской среды.
- Воспроизводимые вычислительные эксперименты, тесты, примеры и метаданные цитирования.

## Доказательность и математический статус

Репозиторий различает определения, гипотезы, предлагаемые утверждения, доказательства, рецензированные результаты и вычислительные свидетельства. Успешный тест или конечный расчёт подтверждает только проверенную область и сам по себе не доказывает математическую теорему без ограничений. Научные утверждения следует оценивать по указанным предположениям и материалам доказательства.

## Быстрый старт

Требуется Python 3.11 или новее.

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## Нативные компоненты

Репозиторий также содержит нативные компоненты на основе CMake. Требуются CMake 3.16 или новее и компиляторы C/C++ для настроенных целей.

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## Документация и цитирование

- [Теория Вьюненко K3](docs/VYUNENKO_THEORY.md)
- [Указатель документации](docs/README.md)
- [Метаданные цитирования](CITATION.cff) и [BibTeX](CITATION.bib)
- [Авторство и происхождение материалов](AUTHORS.md)

## Участие и лицензия

Успешный программный тест не является математическим доказательством. Черновик доказательства не становится независимо проверенным лишь из-за наличия текста. Перед использованием утверждения изучите каноническую запись и предпосылки.

## Навигация и лицензия

- [Research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [Formal proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)

Сохраняйте авторство, ссылки на источники и notices сторонних компонентов. См. [CONTRIBUTING.md](CONTRIBUTING.md) и [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md). Лицензия: [Apache-2.0](LICENSE).

## Материалы для новых участников

- [Начало работы](GETTING_STARTED.ru.md)
- [Частые вопросы](FAQ.ru.md)

## Полнота инженерной организации репозитория
Карта приёмки проекта по шкале 0→100: [профиль инженерной полноты](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md). Машинный контракт путей и workflow: [repository-completeness.v1.json](repository-completeness.v1.json). Проверка запускается командой `python tools/verify_repository_completeness.py`.
