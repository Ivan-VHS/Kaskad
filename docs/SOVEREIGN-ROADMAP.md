# Kaskad — Sovereign Roadmap 2027.1

**Локальный срез единого портфельного плана, не самостоятельная дорожная карта.**  
Канонический источник: [Reaper / SOVEREIGN-ROADMAP.md](https://github.com/Ivan-VHS/Reaper/blob/main/SOVEREIGN-ROADMAP.md)  
Машинный реестр: [sovereign-roadmap.v1.json](https://github.com/Ivan-VHS/Reaper/blob/main/sovereign-roadmap.v1.json)  
Локальная привязка: [sovereign-roadmap.binding.v1.json](sovereign-roadmap.binding.v1.json)  
Репозиторий: Ivan-VHS/Kaskad · SHA источника `cb5c60fa3ab946dc2e64e5469577fb77295b810a`

## Роль и ограничения

**Vyunenko Theory K3 mathematical research corpus**  
Finite base-1000 arithmetic, formal definitions, claims, proof obligations and reproducible computation.

- Keep proof, computation, experiment and implementation as distinct evidence classes.
- A numeric experiment or passing test does not prove a theorem.
- Preserve exact notation, assumptions, citations and open-problem status.
- Do not turn the research repository into a general runtime or operating system.

## Общая очередность

S0 инвентаризация → S1 Reaper semantics/toolchain → S2 безопасная автоматизация → S3 OS/hardware → S4 research/workbenches → S5 engine/game → S6 release/independent verification.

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

## Правило завершения

Статус verified требует реализации на точном commit, свежих успешных обязательных checks и artifact/test evidence с SHA-256. Пропуск, неизвестность или устаревшее подтверждение блокируют продвижение. Менять приоритеты, зависимости и объём можно только в каноническом реестре Reaper.
