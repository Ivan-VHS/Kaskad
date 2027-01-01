# DAK appearance adapter — Ivan-VHS/Kaskad

Scope: mathematical workbench, expression editor, derivation and result panels.

This prepared-opt-in adapter provides three visual token sets: Signal Gold, Ivory and Blackline. Import the stylesheet from the consumer UI and set `data-dak-theme` on its root to activate it. It does not alter calculations, result rendering semantics, precision or proof behavior.

Surfaces: workbench.chrome, expression.editor, derivation.panel, results.surface.

Guard: Does not change calculation semantics, numeric precision, proofs or scientific results.

Check: `node --test integrations/dak-appearance/adapter.test.mjs`. Canonical DAK theme contract: https://github.com/Ivan-VHS/DAK/blob/main/distribution/dak-appearance-theme-contract.v1.json
