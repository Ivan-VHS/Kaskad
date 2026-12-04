# NEXT-10 Development Forecast

**Status:** Repository-wide engineering procedure  
**Purpose:** At every implementation task, maintain a rolling, evidence-based forecast of the next ten meaningful development stages.

## Operating principle

Forecast the next ten *project-specific* stages from the actual task, repository state, architecture, dependencies, risk, available evidence and acceptance criteria. This is a planning horizon, not a promise that the work contains exactly ten stages or that stages must be executed linearly. Mark uncertainty explicitly; never invent certainty or report forecast work as completed.

## Required forecast record

Before implementation, create or update a task-local forecast in the issue, plan, or work log. For substantial work use `docs/engineering/next10/<task-slug>.md`. Each of ten slots records: **stage/outcome**, **reason and dependency**, **evidence/acceptance gate**, **risk/contingency**, **confidence** (High/Medium/Low, evidence-based), and **status** (Predicted/Ready/In progress/Blocked/Verified/Superseded). Include **Known / Inferred / Unknown** explicitly.

## Forecast algorithm

1. **Read before write:** inspect task, applicable `AGENTS.md`, tree, architecture/contracts, manifests, dependency graph, CI, relevant sources/tests, history and plans. For hardware-facing work inspect real backend/device constraints.
2. **Frame outcome:** define behavior, non-goals, compatibility, APIs/ABI/syscalls/data formats, performance/security requirements and release target.
3. **Dependency graph:** decompose into contract-bound deliverables; identify critical path, parallel work and integration boundaries.
4. **Forecast ten stages:** choose domain-specific outcomes, not generic activities. Adapt to language, OS, IDE, package, desktop, hardware or scientific scope.
5. **Attach falsifiable gates:** executable checks, artifacts, review evidence or acceptance criteria.
6. **Expose uncertainty:** evidence-based confidence; investigate high-impact unknowns early.
7. **Execute ready work only:** re-plan after new dependencies, decisions, failed tests or scope changes.
8. **Receding horizon:** after each milestone record evidence, supersede invalid predictions, promote ready work and refill to ten future stages; explain major changes.
9. **Close loop:** verify behavior, tests/build/security checks, diff, docs and operational/release notes as applicable. Report only checks actually run.

## Quality and safety

- Never fabricate repository inspection, tests, benchmarks, hardware access or confidence.
- Forecasts do not authorize destructive actions, deployment, releases, hardware writes or external side effects.
- Preserve existing domain and source-of-truth rules. In Kaskad, protect axioms, definitions, proofs, claims, notation and provenance; computation never substitutes for proof.
- Avoid false precision; state schedule and technical uncertainty.
- For trivial tasks, forecast proportionate small outcomes or explain why fewer meaningful stages exist; never inflate scope artificially.
- Never add production placeholders just to satisfy a forecast.
- A blocked stage names blocker, required evidence and next safe action.

## Default stage taxonomy (adapt)

1. Framing and reconnaissance
2. Requirements, invariants and acceptance contracts
3. Architecture/dependency/risk decision
4. Feasibility spike or proof
5. Core implementation or research artifact
6. Boundary/integration
7. Positive, negative, edge and regression tests
8. System/performance/security/real-target validation
9. Documentation, migration and operational readiness
10. Review, reproducible verification and delivery / next forecast

Slots are rolling: after verification, refresh the horizon rather than retaining a stale list.

## Completion report

Summarize **delivered**, **verified (commands/results)**, **not verified and why**, **forecast changes/assumptions**, and **next ten stages** when work continues.
