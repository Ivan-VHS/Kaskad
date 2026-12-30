# Kaskad: исследовательский корпус теории Вьюненко K3

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проекты портфеля используют общую визуальную оболочку; назначение, технические границы, зрелость и собственная идентичность каждого продукта остаются определяющими.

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

## Установка Kaskad Workbench

Для Workbench и отдельно устанавливаемых компонентов используется пакетный установщик репозитория:

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kaskad-workbench --target ~/Applications/Kaskad
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kaskad
```

Корень пользовательской установки — `~/Applications/Kaskad`; пакет Workbench размещается в `kaskad-workbench/`. Другие ID перечислены в каталоге установщика. См. [руководство установщика](.ivhs-package-manager/README.md) и [каталог пакетов](.ivhs-package-manager/catalog.json).

## Исследовательский сайт и native utilities

Запуск статического исследовательского сайта:

```sh
python -m http.server 8080 --directory site
```

Открой [http://127.0.0.1:8080](http://127.0.0.1:8080). Сайт является слоем представления; канонические определения, утверждения, исследовательские документы и вычислительные свидетельства остаются в репозитории.

![Текущий исследовательский сайт Kaskad](assets/screenshots/kaskad-live-site.png)

Корневой CMake-проект предоставляет нативные инструменты исследовательского поиска и доступа к функциям:

```sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

Python reference package K3 и native utilities — независимые поверхности реализации. Успешная сборка нативных инструментов сама по себе не подтверждает математический статус доказательства.

## Типы свидетельств и их интерпретация

| Тип записи | Что она устанавливает |
|---|---|
| Определение | Значение математического объекта или термина |
| Постулат / предположение | Явно объявленная предпосылка аргумента |
| Теорема с доказательством | Следствие, выведенное при заданных предположениях |
| Гипотеза / conjecture | Открытое утверждение, ожидающее доказательства или контрпримера |
| Независимое ревью | Оценка конкретного аргумента или утверждения |
| Конечный вычислительный тест | Поведение только для фактически исполненных случаев |

Успешный software test не является математическим доказательством. Черновик доказательства не означает автоматического независимого ревью. Конечное вычисление может поддержать или оспорить утверждение, но только в пределах своих входных данных и процедуры. Статус каждого тезиса следует проверять в его канонической записи, а не выводить из краткого описания или схемы.

## Исследовательская документация и управление

- [Полный исследовательский индекс](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [Канонический синтаксис K3](docs/K3_CANONICAL_SYNTAX.md)
- [Арифметика составного основания K3](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [Научная консолидация K3](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Реестр утверждений K3](docs/K3_CLAIM_REGISTRY.json)
- [Эталонные векторы K3](docs/K3_REFERENCE_VECTORS.json)
- [Формальная эпистемическая и доказательная система](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Контрпримеры и границы](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Прослеживаемость реализации](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Книги и распространение](book/README.md)

## Визуальная система, вклад и статус

Проект использует [цветовую систему IVHS Triad 22](design-system/IVHS_COLOR_SYSTEM_V1.md). Канонические 22 цветовых token проверяются командой `python design-system/validate_palette.py`.

- [Начало работы](GETTING_STARTED.md): сборка, запуск и проверка первого поддерживаемого workflow.
- [FAQ](FAQ.md): типичные вопросы и границы проекта.
- [Аудит product core](PRODUCT_CORE_AUDIT_V1.json): выбранные модули, наблюдаемый статус реализации, исходные пути и productization gates.

Аудит — это контракт отбора и интеграции; его статусы не означают подтверждённую runtime- или release-готовность. Перед изменениями прочитай [CONTRIBUTING.md](CONTRIBUTING.md). Лицензия — [Apache-2.0](LICENSE).
