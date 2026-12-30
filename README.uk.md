# Kaskad: дослідницький корпус теорії В'юненка K3

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проєкти портфеля мають спільну візуальну оболонку; призначення, технічні межі, зрілість і власна ідентичність кожного продукту залишаються визначальними.

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проєкт є частиною інженерного портфеля зі спільною візуальною оболонкою; дослідницька ідентичність Kaskad, математична нотація та семантика наукових даних зберігаються. [Стандарт бренду портфеля](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

![Kaskad — Ivan-VHS portfolio hero](docs/uiux/hero.svg)

**IVAN-VHS / IMPERIAL NOIR & GLASS.** Проєкт є частиною інженерного портфеля зі спільною візуальною оболонкою; дослідницька ідентичність Kaskad, математична нотація та семантика наукових даних зберігаються. [Стандарт бренду портфеля](https://github.com/Ivan-VHS/Reaper/blob/main/docs/IVAN_VHS_PORTFOLIO_BRAND_STANDARD_V1.md).

**Математичне дослідження позиційної системи K3 з формальними, обчислювальними та пояснювальними матеріалами.**

[English](README.md) · **Українська** · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

## Предмет дослідження

Kaskad розвиває та документує теорію В'юненка K3. Її базовий позиційний об'єкт — скінченна послідовність цілих коефіцієнтів із основою:

\[
B = 1000 = 10^3,\qquad N = \sum_{i=0}^{m} a_i B^i.
\]

Символ 'k' розділяє сусідні позиційні групи тисяч. Це роздільник груп, а не знак множення.

## Вміст репозиторію

- Формальний дослідницький корпус із визначеннями, припущеннями, твердженнями та зобов'язаннями щодо доведень.
- Точна скінченна арифметика та довідкова реалізація на Python.
- Алгебраїчні, теоретико-числові, комбінаторні, ймовірнісні й топологічні розширення.
- Нативні компоненти C11/C++ та інструменти дослідницького середовища.
- Відтворювані обчислювальні експерименти, тести, приклади й метадані цитування.

## Доказовість і математичний статус

Репозиторій розрізняє визначення, гіпотези, запропоновані твердження, доведення, рецензовані результати та обчислювальні свідчення. Успішний тест або скінченний розрахунок підтверджує лише перевірену область і сам по собі не доводить математичну теорему без обмежень. Наукові твердження потрібно оцінювати за наведеними припущеннями й матеріалами доведення.

## Швидкий старт

Потрібен Python 3.11 або новіший.

~~~bash
python -m pip install -e ".[test]"
python -m pytest
~~~

## Нативні компоненти

Репозиторій також містить нативні компоненти на основі CMake. Потрібні CMake 3.16 або новіший та компілятори C/C++ для налаштованих цілей.

~~~bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
~~~

## Документація та цитування

- [Теорія В'юненка K3](docs/VYUNENKO_THEORY.md)
- [Покажчик документації](docs/README.md)
- [Метадані цитування](CITATION.cff) і [BibTeX](CITATION.bib)
- [Авторство та походження матеріалів](AUTHORS.md)

## Участь і ліцензія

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
