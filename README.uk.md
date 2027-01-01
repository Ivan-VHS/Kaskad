<!-- Kaskad README · Українська · top-tier repository identity v1 -->
<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />
<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research site screenshot" width="100%" />

# Kaskad — дослідницький корпус теорії K3 Виюненка

**Скінченна каскадна арифметика з основою 1000, формальні твердження та відтворювані обчислювальні моделі.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-Mathematics-171717?style=for-the-badge" alt="Mathematical research corpus" />
<img src="https://img.shields.io/badge/Core-Radix%201000-d4af37?style=for-the-badge" alt="Radix 1000" />
<img src="https://img.shields.io/badge/Method-Proofs%20%7C%20Code%20%7C%20Evidence-171717?style=for-the-badge" alt="Proofs code and evidence" />
</div>

## Огляд

Kaskad структурує дослідницьку програму «Теорія K3 Виюненка» навколо означень, формальних тверджень, зобов’язань доведення, еталонних реалізацій і відтворюваних експериментів. Unified Cascade Theory (KASKAD-UCT) поєднує незалежно визначені математичні теорії явними зв’язками з доказовою базою, не зводячи різні предметні області до штучної спільної системи аксіом.

## Дослідницькі можливості

- Основи: скінченні каскадні числа з основою 1000 та їх арифметика.
- Формальна структура: означення, припущення, теореми, зобов’язання доведення й відкриті задачі.
- Обчислювальні докази: еталонний код, точні скінченні тести та відтворювані експерименти.
- Зв’язки теорій: типізовані посилання між окремими математичними областями.
- Дослідницька бібліотека: версійовані рукописи, реєстри та машинозчитувані метадані.

## Математичний об’єкт

```text
N = Σ(aᵢ × 1000ⁱ)

Символ k розділяє сусідні позиційні групи тисяч; це роздільник груп, а не знак множення.
```

## Дослідницький процес

Сформулювати означення → задати припущення → записати твердження → визначити зобов’язання доведення → перевірити скінченні випадки → опублікувати докази й поточний статус.

## Швидкий старт

Для дослідницьких модулів `.rpr` потрібен CLI/runtime Reaper. CMake 3.16+ і сумісний нативний компілятор необов’язкові та потрібні лише для нативних обчислювальних провайдерів.

```bash
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

## Дисципліна доказів

Означення, формальні доведення, скінченні обчислювальні тести та емпіричні дані є різними типами обґрунтування. Успішний скінченний тест не доводить загальну теорему. Кожне твердження має посилатися на поточний статус доведення та відкриті зобов’язання.

## Розподіл відповідальності

Reaper `.rpr` відповідає за дослідницькі процеси, перевірку й відтворюване виконання. Математичні означення, записи доведень і вихідні рукописи залишаються канонічним дослідницьким матеріалом; нативні провайдери є допоміжними засобами обчислення.

## Документація

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](reaper/)
- [Tests and computational evidence](tests/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Необов’язкові нативні обчислення

Необов’язкові нативні провайдери налаштовуються окремо:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Участь і ліцензія

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>
