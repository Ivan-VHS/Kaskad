# Kaskad — Sovereign Roadmap 2027.1

**Локальный срез единого портфельного плана; не самостоятельная дорожная карта.**  
Канонический источник: [Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
Машинный реестр: [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
Локальная привязка: [sovereign-roadmap.binding.v1.json](sovereign-roadmap.binding.v1.json)  
Репозиторий: Ivan-VHS/Kaskad · SHA источника `c34b5f187a8f27f731089bf490698934e52e8b80`

## Роль и границы

**Vyunenko Theory K3 mathematical research corpus**  
Finite base-1000 arithmetic, formal definitions, claims, proof obligations and reproducible computation.

- Keep proof, computation, experiment and implementation as distinct evidence classes.
- A numeric experiment or passing test does not prove a theorem.
- Preserve exact notation, assumptions, citations and open-problem status.
- Do not turn the research repository into a general runtime or operating system.

## Единый порядок фаз

S0 — инвентаризация → S1 — Reaper semantics/toolchain → S2 — безопасная автоматизация и SVG quality gate → S3 — OS/hardware evidence → S4 — research/workbenches → S5 — game engine/game → S6 — releases/independent verification.

## Задачи владельца

### KAS-001 — Ratify definitions, assumptions, notation and claim provenance
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** нет  
**Приёмка:** machine-readable definitions and explicit open/accepted/proved states

### KAS-002 — Verify exact base-1000 arithmetic and canonical reference implementation
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** KAS-001  
**Приёмка:** exact vectors, normalization and independent reference tests

### KAS-003 — Build claim/proof-obligation graph and formal proof workflow
**Фаза:** S4 · **Статус:** planned · **Риск:** medium  
**Зависимости:** KAS-001, KAS-002  
**Приёмка:** proof status cannot be promoted by numerical experiments

### KAS-004 — Reproduce computational papers and research releases
**Фаза:** S6 · **Статус:** planned · **Риск:** medium  
**Зависимости:** KAS-002, KAS-003  
**Приёмка:** environment, inputs, code, hashes, citations and open limitations included

### KAS-005 — Operate institute governance, independent review and evidence-led external recognition
**Фаза:** S4 · **Статус:** planned · **Риск:** high  
**Зависимости:** KAS-001, KAS-003  
**Приёмка:** the Institute and book series remain distinct; statutes, roles, decision logs, review submissions and external outcomes are versioned; claimed recognition is backed by an independently verifiable record; planned applications are not reported as recognition

### KAS-006 — Build and publish the Kaskad book series from canonical research sources
**Фаза:** S6 · **Статус:** planned · **Риск:** medium  
**Зависимости:** KAS-001, KAS-003, KAS-005  
**Приёмка:** canonical manuscript, source provenance manifest, editorial review, reproducible PDF/EPUB/HTML artifacts where supported, formula/font/link validation, version tag and archive are produced; preflight is not represented as a public release

## Глобальное правило SVG

Каждый SVG во всех репозиториях должен быть не менее 209920 байт (205 × 1024). Файл остаётся валидным, визуальный результат и доступность сохраняются; увеличивать размер бессмысленным padding запрещено. Проверку и критерии ведёт RPR-014 в каноническом реестре.

## Завершение

verified требует реализации на точном commit, свежих обязательных checks и artifact/test evidence с SHA-256. Отсутствующие, пропущенные или устаревшие проверки не считаются PASS. Приоритеты, зависимости и статус меняются только в каноническом реестре Reaper.
