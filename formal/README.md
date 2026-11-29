# Machine-checked formalization


## 🧸 Kids’ Corner

**What is this?** This folder is reserved for proofs that a computer proof tool can check step by step. The current project says that no proof-assistant project has been adopted here.

**How do I use it?** Read the status note first. A human-written proof belongs in the theory documents; a machine-checked proof needs a real proof-assistant project and a recorded result.

**Remember:** Do not call a theorem computer-verified just because it is written in a file or checked by a normal test.

**Little dictionary:** proof assistant = a tool that checks proof steps; formalization = writing the proof in a form that tool can check.


> Cascade Edition 1.0.0 · Status: no proof-assistant project has been adopted.

This directory is reserved for machine-checkable formalizations. At this revision Kaskad has no Lean, Coq, Agda, Isabelle, or SMT proof project. No theorem in the claim registry is marked as proof-assistant verified.

Human-readable proofs remain in the canonical theory and specialized chapters. The index at `docs/03-proofs-and-theorems/README.md` and the claim registry record proof references, assumptions, and dependencies; neither converts a written proof into a machine-checked one.

Exact reference computations and finite vectors belong under `src/kaskad_k3/` and `tests/vectors/`. Their results are bounded computational evidence, not formal proofs.

Before a proof assistant is selected, the project must specify the logic, foundational libraries and imported axioms, toolchain version, mapping from claim IDs to formal theorem names, formalized scope, reproducible local command, CI integration, and review policy. Empty placeholder files are not formalization.
