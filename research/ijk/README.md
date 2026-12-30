# IJK research track

**Model:** IJK Interaction–Power–Constraint (IJK-IPC)  
**Version:** 0.2.0  
**Reference date:** 2026-12-25  
**Status:** static algebraic model candidate; conditional proofs and nondegenerate structural-identifiability results included; subject-domain IJK-THX specialization tested on a chronological holdout from one published study; independent laboratory replication and external proof review not performed.

## Canonical document

Read [IJK — coupled interaction, power-response and constraint model](../../docs/IJK_INTERACTION_POWER_CONSTRAINT_MODEL_V1.md).

## Track contents

- The canonical document records the normalized equations, formal input-output map, theorem proofs, exact O-elimination invariant, input Jacobian and rank strata, parameter identifiability, dimensionless scaling, exact reference example, literature context and a falsifiable statistical protocol.
- [CLAIM_REGISTRY.v1.json](CLAIM_REGISTRY.v1.json) is the machine-readable register of definitions, proved conditional claims, the exact example and open research obligations.

## Canonical equations

\[
I=i(pP-YT+OG),\qquad
J=O+CP^L,\qquad
K=o\quad(H\ne0).
\]

The third equation is the reduced form of the supplied \(K-o=0/H\) expression under \(H\ne0\).

## Evidence boundary

The algebraic consequences are proved relative to the declared interpretation and assumptions. The exact reference case is a hand-checked arithmetic fixture, not an empirical observation. The interaction-product and shifted-power forms have known counterparts in regression and nonlinear modelling. Novelty of the combined construction is not established. Do not describe IJK as an experimentally confirmed theory or as a new law of nature.

## Next research gates

1. Confirm the intended parsing of the original symbols.
2. Assign a concrete domain, operational measurements and units.
3. Analyse parameter identifiability and preregister a suitable experiment.
4. Compare against baseline models on held-out data.
5. Obtain independent mathematical review and empirical replication.

The current model is static, not dynamical. The K block reduces to K=o and H is unidentifiable in the current syntax. No DOI, arXiv identifier, journal acceptance or external recognition is claimed.


## v0.2.0 mathematical strengthening

- The model is typed as a static map \(F_\theta:\mathbb R_{>0}\times\mathbb R^4\to\mathbb R^2\), plus a separate scalar constraint.
- The exact common-offset invariant \(I-iGJ=i(pP-YT-CGP^L)\) is proved.
- The full input Jacobian and its rank-one singular set are stated and proved.
- I-block identifiability is reduced to a full-rank design matrix and the single testable coefficient restriction \(\beta+\gamma=0\).
- J-block parameters are shown globally identifiable from an exact open-interval curve in the nondegenerate case \(A L\ne0\), and locally identifiable from three distinct positive inputs.
- Degenerate regimes \(A=0\), \(L=0\), and the structurally absent \(H\) are recorded.
- The power law is normalized by a reference scale to avoid logarithms of dimensional quantities and to make the exponent fit dimensionally coherent.

These are conditional mathematical results under the working parse. They do not constitute machine-checked proof, empirical support, or a novelty claim.


The J-block analysis distinguishes independently measured per-observation offsets from a constant unknown offset; their parameter sets and identifiability conditions differ. See the canonical specification §§16.2 and 18.


## Предметная специализация: IJK-THX

[Теория двухпоточного теплообменника](../../docs/IJK_THERMAL_EXCHANGER_DOMAIN_MODEL_V1.md) задаёт измеряемый смысл всех переменных для вода–воздух радиатора, выводит энергетический баланс из первого закона термодинамики и документирует тест на опубликованных данных Zhao (2025).

[Машиночитаемые агрегированные блоки](THERMAL_EXCHANGER_BLOCKS.v1.json) содержат 137 режимов: 91 обучающий и 46 хронологических holdout-блоков. Это отложенная проверка внутри одного исследования, не независимая лабораторная репликация.

**Результат на holdout:** энергетический остаток \(K\) имеет RMSE 1.385 kW (22.2% нормированной величины). Исходный степенной блок \(J\) имеет RMSE 11.17 °C; простой аффинный базис — 3.68 °C. Следовательно, первая формула имеет классический термодинамический смысл, но текущая степенная зависимость не подтверждена как переносимая модель выхода теплообменника.

В этой специализации \(p=Y\) — один секущий теплоёмкостный расход горячего потока, а не два независимых параметра. Доказательство использует энтальпийную разность, поэтому сохраняет размерностную и энергетическую согласованность.
