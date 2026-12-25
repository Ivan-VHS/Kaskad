# Kaskad

<!-- README_LANGUAGE_SWITCHER -->
**Языки:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->
> Карта проектов: [единый каталог проектов Ivan-VHS](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_INDEX.md).

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проект входит в инженерный портфель с общей визуальной оболочкой; исследовательская идентичность Kaskad, математическая нотация и семантика научных данных сохраняются. [Стандарт портфельного бренда](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

**Математическое исследование позиционной системы K3 с формальными, вычислительными и пояснительными материалами.**

Kaskad объединяет определения, утверждения, обязательства доказательства, вычислительные эксперименты и публикации с отслеживаемым происхождением. Python-пакет служит точной reference-реализацией конечных операций K3. Native C-инструменты и статический исследовательский сайт являются отдельными поверхностями реализации.

[![CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml)

## Структура исследования

| Слой | Содержание |
|---|---|
| Основания | Каноническая терминология, предпосылки и определения |
| Система K3 | Позиционная запись с основанием 1000, синтаксис и конечные операции |
| Утверждения и доказательства | Реестр утверждений, обязательства доказательства, выводы и статус рецензирования |
| Контрпримеры | Известные границы, неудачные случаи и открытые вопросы |
| Вычислительные свидетельства | Воспроизводимые конечные эксперименты и трассировка реализации |
| Публикации | Тексты для читателей, построенные на первичных записях |
| Research website | Статическая навигация и презентационный слой |

Сайт не является источником математической истины. Канонические определения, предпосылки, записи доказательств и вычислительные процедуры находятся в репозитории.

## Позиционная система K3

Основание K3: B = 1000 = 10^3. Конечное значение представляется позиционными группами с каноническими коэффициентами от 0 до 999. Каждый коэффициент умножается на соответствующую степень 1000. Разделитель k отделяет позиционные группы и не является оператором умножения. Нули, необходимые для канонической записи, должны сохраняться.

Python reference package реализует разбор, форматирование, нормализацию, точную целочисленную арифметику, сравнение и сериализацию конечных значений K3. API конечных мер K3-TI использует точную рациональную арифметику. Непрерывные интегралы и приближения с плавающей точкой не входят в этот точный API.

## Установка Python package

Требуется Python 3.11+.

~~~sh
python -m pip install -e .
~~~

~~~python
from kaskad_k3 import add, parse_k3, format_k3

total = add("1k", "1")
value = parse_k3("1k1")

assert total == "1k1"
assert value == 1001
assert format_k3(value) == "1k1"
~~~

## Запуск исследовательского сайта

Требуется Python 3 и современный браузер.

~~~sh
python -m http.server 8080 --directory site
~~~

Откройте [http://127.0.0.1:8080](http://127.0.0.1:8080). Статический сайт является презентационным слоем; диаграммы и резюме не являются математическими доказательствами.

## Сборка native utilities

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

Python reference package и native utilities — независимые реализации. Успешная сборка не доказывает истинность математического утверждения.

## Как читать свидетельства

| Запись | Значение |
|---|---|
| Определение | Значение математического объекта или термина |
| Предпосылка / постулат | Исходное допущение аргумента |
| Теорема с доказательством | Вывод при указанных предпосылках |
| Гипотеза / conjecture | Открытое утверждение, требующее доказательства или контрпримера |
| Независимая рецензия | Оценка конкретного аргумента или утверждения |
| Конечное вычисление | Свидетельство только для реально выполненных входных данных и процедуры |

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
