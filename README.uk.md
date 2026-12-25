# Kaskad

<!-- README_LANGUAGE_SWITCHER -->
**Мови:** [English](README.md) · [简体中文](README.zh-CN.md) · [Русский](README.ru.md) · [Українська](README.uk.md)
<!-- /README_LANGUAGE_SWITCHER -->
> Мапа проєктів: [єдиний каталог проєктів Ivan-VHS](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_INDEX.md).

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проєкт є частиною інженерного портфеля зі спільною візуальною оболонкою; дослідницька ідентичність Kaskad, математична нотація та семантика наукових даних зберігаються. [Стандарт бренду портфеля](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

**Математичне дослідження позиційної системи K3 з формальними, обчислювальними та пояснювальними матеріалами.**

Kaskad об’єднує визначення, твердження, зобов’язання щодо доведення, обчислювальні експерименти й публікації з простежуваним походженням. Python-пакет є точною reference-реалізацією скінченних операцій K3. Native C-інструменти та статичний дослідницький сайт — окремі поверхні реалізації.

[![CI](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/ci.yml)
[![CodeQL](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/Ivan-VHS/Kaskad/actions/workflows/codeql.yml)

## Структура дослідження

| Шар | Вміст |
|---|---|
| Основи | Канонічна термінологія, припущення та визначення |
| Система K3 | Позиційний запис з основою 1000, синтаксис і скінченні операції |
| Твердження й доведення | Реєстр тверджень, зобов’язання щодо доведення, виведення та статус рецензування |
| Контрприклади | Відомі межі, невдалі випадки й відкриті питання |
| Обчислювальні свідчення | Відтворювані скінченні експерименти та трасування реалізації |
| Публікації | Матеріали для читачів, створені на основі первинних записів |
| Research website | Статична навігація та презентаційний шар |

Сайт не є джерелом математичної істини. Канонічні визначення, припущення, записи доведень і обчислювальні процедури залишаються в репозиторії.

## Позиційна система K3

Основа K3: B = 1000 = 10^3. Скінченне значення подається позиційними групами з канонічними коефіцієнтами від 0 до 999. Кожен коефіцієнт множиться на відповідний степінь 1000. Роздільник k відокремлює позиційні групи й не є оператором множення. Нулі, потрібні для канонічного запису, необхідно зберігати.

Python reference package реалізує розбір, форматування, нормалізацію, точну цілочисельну арифметику, порівняння та серіалізацію скінченних значень K3. API скінченних мір K3-TI використовує точну раціональну арифметику. Неперервні інтеграли та наближення з плаваючою комою не входять до цього точного API.

## Встановлення Python package

Потрібен Python 3.11+.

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

## Запуск дослідницького сайту

Потрібен Python 3 і сучасний браузер.

~~~sh
python -m http.server 8080 --directory site
~~~

Відкрийте [http://127.0.0.1:8080](http://127.0.0.1:8080). Статичний сайт є презентаційним шаром; діаграми та резюме не є математичними доведеннями.

## Збирання native utilities

~~~sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

Python reference package і native utilities — незалежні реалізації. Успішне збирання не доводить істинність математичного твердження.

## Як читати свідчення

| Запис | Значення |
|---|---|
| Визначення | Значення математичного об’єкта або терміна |
| Припущення / постулат | Вихідна передумова аргументу |
| Теорема з доведенням | Виведення за зазначених передумов |
| Гіпотеза / conjecture | Відкрите твердження, що потребує доведення або контрприкладу |
| Незалежна рецензія | Оцінка конкретного аргументу чи твердження |
| Скінченне обчислення | Свідчення лише для фактичних входів і процедури |

Успішний програмний тест не є математичним доведенням. Чернетка доведення не стає незалежно перевіреною лише через наявність тексту. Перед використанням твердження прочитайте канонічний запис і припущення.

## Навігація та ліцензія

- [Research index](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [K3 canonical syntax](docs/K3_CANONICAL_SYNTAX.md)
- [K3 claim registry](docs/K3_CLAIM_REGISTRY.json)
- [Formal proof framework](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Counterexamples and boundaries](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Implementation traceability](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Scientific documentation standard](docs/SCIENTIFIC_MATHEMATICAL_DOCUMENTATION_STANDARD.md)

Зберігайте авторство, посилання на джерела й notices сторонніх компонентів. Див. [CONTRIBUTING.md](CONTRIBUTING.md) і [ATTRIBUTION_AND_RIGHTS.md](docs/ATTRIBUTION_AND_RIGHTS.md). Ліцензія: [Apache-2.0](LICENSE).

## Матеріали для нових учасників

- [Початок роботи](GETTING_STARTED.uk.md)
- [Поширені запитання](FAQ.uk.md)

## Повнота інженерної організації репозиторію
Карта приймання проєкту за шкалою 0→100: [профіль інженерної повноти](docs/REPOSITORY_ENGINEERING_COMPLETENESS_V1.md). Машинний контракт шляхів і workflow: [repository-completeness.v1.json](repository-completeness.v1.json). Перевірка запускається командою `python tools/verify_repository_completeness.py`.

## Встановлення Kaskad Workbench

Для Workbench та окремих компонентів використовується пакетний інсталятор репозиторію:

```sh
python .ivhs-package-manager/installer.py
python .ivhs-package-manager/installer.py list
python .ivhs-package-manager/installer.py install kaskad-workbench --target ~/Applications/Kaskad
python .ivhs-package-manager/installer.py verify --target ~/Applications/Kaskad
```

Корінь користувацького встановлення — `~/Applications/Kaskad`; пакет Workbench розміщується в `kaskad-workbench/`. Інші ID наведено в каталозі інсталятора. Див. [інструкцію інсталятора](.ivhs-package-manager/README.md) і [каталог пакетів](.ivhs-package-manager/catalog.json).

## Дослідницький сайт і native utilities

Запуск статичного дослідницького сайту:

```sh
python -m http.server 8080 --directory site
```

Відкрий [http://127.0.0.1:8080](http://127.0.0.1:8080). Сайт є шаром представлення; канонічні визначення, твердження, дослідницькі документи та обчислювальні свідчення залишаються в репозиторії.

![Поточний дослідницький сайт Kaskad](assets/screenshots/kaskad-live-site.png)

Кореневий CMake-проєкт надає нативні інструменти дослідницького пошуку й доступу до функцій:

```sh
cmake -S . -B build
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

Python reference package K3 і native utilities — незалежні поверхні реалізації. Успішне збирання нативних інструментів саме по собі не підтверджує математичний статус доведення.

## Типи свідчень та їх тлумачення

| Тип запису | Що він встановлює |
|---|---|
| Визначення | Значення математичного об'єкта або терміна |
| Постулат / припущення | Явно оголошена передумова аргументу |
| Теорема з доведенням | Наслідок, виведений за заданих припущень |
| Гіпотеза / conjecture | Відкрите твердження, що потребує доведення або контрприкладу |
| Незалежний review | Оцінка конкретного аргументу або твердження |
| Скінченний обчислювальний тест | Поведінка лише для фактично виконаних випадків |

Успішний software test не є математичним доведенням. Чернетка доведення не означає автоматичного незалежного review. Скінченне обчислення може підтримати або поставити під сумнів твердження лише в межах власних вхідних даних і процедури. Статус кожного твердження потрібно перевіряти в його канонічному записі, а не виводити з короткого опису чи схеми.

## Дослідницька документація та управління

- [Повний дослідницький індекс](docs/INDEX.md)
- [V'yunenko Theory](docs/VYUNENKO_THEORY.md)
- [Канонічний синтаксис K3](docs/K3_CANONICAL_SYNTAX.md)
- [Арифметика складеної основи K3](docs/K3_COMPOSITE_RADIX_ARITHMETIC.md)
- [Наукова консолідація K3](docs/K3_SCIENTIFIC_CONSOLIDATION.md)
- [Реєстр тверджень K3](docs/K3_CLAIM_REGISTRY.json)
- [Еталонні вектори K3](docs/K3_REFERENCE_VECTORS.json)
- [Формальна епістемічна система та framework доведень](docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md)
- [Контрприклади й межі](docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md)
- [Простежуваність реалізації](docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md)
- [Книги та поширення](book/README.md)

## Візуальна система, внесок і статус

Проєкт використовує [кольорову систему IVHS Triad 22](design-system/IVHS_COLOR_SYSTEM_V1.md). Канонічний контракт 22 кольорових token перевіряється командою `python design-system/validate_palette.py`.

- [Початок роботи](GETTING_STARTED.md): збирання, запуск і перевірка першого підтримуваного workflow.
- [FAQ](FAQ.md): типові запитання та межі проєкту.
- [Аудит product core](PRODUCT_CORE_AUDIT_V1.json): відібрані модулі, спостережуваний стан реалізації, шляхи вихідного коду та productization gates.

Аудит є контрактом відбору й інтеграції; його статуси не означають підтвердженої runtime- або release-готовності. Перед змінами прочитай [CONTRIBUTING.md](CONTRIBUTING.md). Ліцензія — [Apache-2.0](LICENSE).
