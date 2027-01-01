# Kaskad — Sovereign Roadmap 2027.1

**Срез единого портфельного плана.** Самостоятельной дорожной картой этот файл не является.  
**Канонический источник:** [Ivan-VHS/Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
**Машинный реестр:** [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
**Локальная привязка:** sovereign-roadmap.binding.v1.json  
**Версия:** 2027.1 · **Репозиторий:** Ivan-VHS/Kaskad

## Назначение и границы

**Роль:** Vyunenko Theory K3 mathematical research corpus.  
**Фокус:** Finite base-1000 arithmetic, formal definitions, claims, proof obligations and reproducible computation.

- Keep proof, computation, experiment and implementation as distinct evidence classes.
- A numeric experiment or passing test does not prove a theorem.
- Preserve exact notation, assumptions, citations and open-problem status.
- Do not turn the research repository into a general runtime or operating system.

## Порядок портфеля

- **S0:** единая инвентаризация, владение, binding и консолидация документов.
- **S1:** семантика и toolchain Reaper.
- **S2:** типизированные межрепозиторные контракты и безопасная автоматизация.
- **S3:** нативная система, hardware и evidence.
- **S4:** исследовательские и производственные workbenches.
- **S5:** игровой движок и игра-клиент.
- **S6:** релизы, совместимость и независимая проверка.

Локальный список ниже показывает только задачи-владельцы этого репозитория. Зависимости и статусы синхронизируются с каноническим JSON. Нельзя переупорядочивать задачи локально или считать зависимость выполненной без receipt.

## Задачи репозитория

### KAS-001 — Ratify definitions, assumptions, notation and claim provenance
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** нет  
**Приёмка:** machine-readable definitions and explicit open/accepted/proved states

### KAS-002 — Verify exact base-1000 arithmetic and canonical reference implementation
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** KAS-001  
**Приёмка:** exact vectors, normalization and independent reference tests

### KAS-003 — Build claim/proof-obligation graph and formal proof workflow
**Фаза:** S4 · **Статус:** planned  
**Зависимости:** KAS-001, KAS-002  
**Приёмка:** proof status cannot be promoted by numerical experiments

### KAS-004 — Reproduce computational papers and research releases
**Фаза:** S6 · **Статус:** planned  
**Зависимости:** KAS-002, KAS-003  
**Приёмка:** environment, inputs, code, hashes, citations and open limitations included

## Критерий завершения

Статус **verified** допустим только при наличии результата реализации на точном commit, свежих успешных обязательных checks и artifact/test evidence с SHA-256. Отсутствующие или устаревшие данные не являются PASS.

## Исполнение

Reaper формирует порядок и проверяет условия. Реализация производится в этом репозитории его нативными инструментами и языками. До прохождения S2 удалённое автономное изменение репозитория запрещено; локальные изменения — только на чистой topic branch с явным подтверждением, ограниченными путями и восстановлением.
