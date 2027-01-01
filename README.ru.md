<!-- Kaskad README · Русский · top-tier repository identity v1 -->
<div align="center">
<img src="assets/kaskad-uct-architecture.svg" alt="Kaskad Unified Cascade Theory architecture" width="100%" />
<img src="assets/screenshots/kaskad-live-site.png" alt="Kaskad research site screenshot" width="100%" />

# Kaskad — исследовательский корпус теории K3 Виюненко

**Конечная каскадная арифметика с основанием 1000, формальные утверждения и воспроизводимые вычислительные модели.**

[English](README.md) · [Українська](README.uk.md) · [Русский](README.ru.md) · [简体中文](README.zh-CN.md)

<img src="https://img.shields.io/badge/Research-Mathematics-171717?style=for-the-badge" alt="Mathematical research corpus" />
<img src="https://img.shields.io/badge/Core-Radix%201000-d4af37?style=for-the-badge" alt="Radix 1000" />
<img src="https://img.shields.io/badge/Method-Proofs%20%7C%20Code%20%7C%20Evidence-171717?style=for-the-badge" alt="Proofs code and evidence" />
</div>

## Обзор

Kaskad организует исследовательскую программу «Теория K3 Виюненко» вокруг определений, формальных утверждений, обязательств доказательства, эталонных реализаций и воспроизводимых экспериментов. Unified Cascade Theory (KASKAD-UCT) связывает независимо определённые математические теории явными отношениями с доказательной базой, не сводя разные предметные области к искусственной общей системе аксиом.

## Исследовательские возможности

- Основания: конечные каскадные числа с основанием 1000 и их арифметика.
- Формальная структура: определения, предположения, теоремы, обязательства доказательства и открытые задачи.
- Вычислительные свидетельства: эталонный код, точные конечные тесты и воспроизводимые эксперименты.
- Связи теорий: типизированные ссылки между отдельными математическими областями.
- Исследовательская библиотека: версионированные рукописи, реестры и машиночитаемые метаданные.

## Математический объект

```text
N = Σ(aᵢ × 1000ⁱ)

Символ k разделяет соседние позиционные группы тысяч; это разделитель групп, а не знак умножения.
```

## Исследовательский процесс

Сформулировать определение → указать предположения → зафиксировать утверждение → определить обязательства доказательства → проверить конечные случаи → опубликовать свидетельства и текущий статус.

## Быстрый старт

Для исследовательских модулей `.rpr` требуется CLI/runtime Reaper. CMake 3.16+ и совместимый нативный компилятор необязательны и нужны только для нативных вычислительных провайдеров.

```bash
reaper reaper/k3_radix_arithmetic.rpr
reaper reaper/k3_radix_arithmetic_tests.rpr
```

## Дисциплина доказательств

Определения, формальные доказательства, конечные вычислительные тесты и эмпирические данные — разные виды обоснования. Успешный конечный тест не доказывает общую теорему. Каждое утверждение должно быть связано с текущим статусом доказательства и открытыми обязательствами.

## Распределение ответственности

Reaper `.rpr` отвечает за исследовательские процессы, проверки и воспроизводимое исполнение. Математические определения, записи доказательств и исходные рукописи остаются каноническим исследовательским содержанием; нативные провайдеры служат вспомогательными вычислительными средствами.

## Документация

- [Unified theory and second-volume manuscript](docs/KASKAD_UNIFIED_THEORY.md)
- [Research corpus](docs/)
- [Reaper research modules](reaper/)
- [Tests and computational evidence](tests/)
- [Contributing](CONTRIBUTING.md)
- [License](LICENSE)

## Необязательные нативные вычисления

Необязательные нативные провайдеры настраиваются отдельно:

```bash
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

## Участие и лицензия

Contributions should preserve the distinction between definitions, conjectures, proofs and computational evidence. See [CONTRIBUTING.md](CONTRIBUTING.md) and [LICENSE](LICENSE).

---

<sub>Maintained by [Ivan-VHS](https://github.com/Ivan-VHS). Mathematical claims are presented with their current proof status; finite computation is not presented as a general proof.</sub>
