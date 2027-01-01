# Kaskad — Unified Master Roadmap 2027

**Document ID:** KASKAD-MASTER-ROADMAP/2.0.0  
**Role:** Mathematical research corpus, K3 foundations, KASKAD-UCT typed theory bridges, exact computation and reproducible mathematical evidence.

## 0. Research authority and epistemic discipline

This is the sole combined Kaskad roadmap and research delivery register. Canonical manuscripts, formal specifications, proof records, claim registries, computational packages and citation sources remain the underlying content; this master integrates them by workstream and dependency.

Research claims are never promoted by document presence, catalogue size, passing tests, build success or visualization. Mathematical proof, implementation conformance, finite computational evidence, empirical experiment, independent review and external scientific reception are separate evidence axes. Every result is tied to a specific theory, stated assumptions and identifiable revision. Missing evidence is not positive evidence.

KASKAD-UCT connects independently typed theories through explicit bridges. No theory inherits another theory's axioms, semantics or proof status automatically. Applied models and source code are not themselves theorems.

## 1. Canonical theory structure

### K3 foundational arithmetic

Canonical base: B = 1000 = 10^3 = 2^3 × 5^3; digit set D_B = {0,…,999}; coefficients are indexed from the least-significant position. A canonical value is represented by a finite normalized positional profile; the separator k is a positional-group separator, not multiplication.

Core definitions distinguish raw finite profiles over integers, canonical digit profiles, canonical K3 words, integers, integer polynomials and application objects. For a raw finite profile c, evaluation is ev_B(c)=Σ c_i B^i; raw polynomial representations need not be injective. Canonicalization selects a unique normalized representative. Sign is a separate typed value paired with a non-negative canonical magnitude; negative raw coefficients are not silently treated as negative canonical digits.

Required foundational work: formal grammar and unique parsing, semantic value map, normalization/carry/borrow recurrence, termination proof, conservation invariant, arithmetic, divisibility depth, residue structures, ultrametric distance, completion constructions, algebraic extensions and exact typed interfaces to applications.

### Constructive research programme — 50 blocks

The existing CONSTRUCTIVE_RESEARCH_ROADMAP.md contains 50 constructive blocks. Preserve its original block IDs and statuses. Consolidate them into the following dependency families rather than treating the block count as completion:

1. Axiom/postulate passports, formulation/motivation/consequences, model and countermodel; independence only with explicit models.
2. Canonical syntax and BNF grammar, semantics, unique normal form, zero-coordinate representation and end-to-end codec.
3. Value preservation, Euclidean normalization, carry/borrow termination and boundary cases including positive, zero and negative inputs.
4. Algebraic operations: addition, multiplication, convolution, normalization compatibility, sign extension, semiring/ring distinctions and endomorphism models.
5. Divisibility by powers of B, residue rings, valuation/depth, distance and strong triangle inequality with proof obligations.
6. Completion/inverse-limit constructions, including the distinction between a mathematical Z2 × Z5 construction and a software package that does not implement that completion.
7. Geometry, topology, fractal, probability, information and other extension models with independent object universes and typed maps.
8. Computational implementations, exact vectors, counterexamples, finite exhaustive ranges and reproducible research outputs.
9. Documentation, theorem dependency DAG, notation consistency, source/citation history and independent proof review.
10. Rejected or corrected formulations retained with rationale rather than silently erased.

### K3 Cascade Architecture

Keep separate types for D_B, raw coefficient profiles, canonical profiles, K3 words, Z, Z[X], geometrical spaces and separately declared signal/graph/application spaces. A map between types requires a named definition and preservation conditions. A geometric point is not a K3 integer without a specified encoding. Normalization tests do not replace proofs of preservation, uniqueness or termination.

## 2. Research roadmap P0–P9

**P0 Source and provenance:** inventory canonical manuscripts, source snapshots, assumptions, theorem citations, revision identifiers and external references. Gate: every source/claim resolves to a revision and provenance record.

**P1 Foundations and definitions:** freeze base notation, universes, grammar, semantic evaluation, sign/normal-form rules and definitions. Gate: cross-document notation consistency and exact semantic test vectors.

**P2 Claim decomposition:** split composite statements into atomic claims; assign stable IDs, assumptions, dependencies, proof obligations and status. Gate: acyclic theorem/claim dependency DAG with stale-dependent invalidation.

**P3 Proof construction:** formalize lemmas/theorems, proof structure, counterexample conditions and independence models. Gate: explicit proof review; unreviewed arguments stay proof_written_pending_independent_review.

**P4 Exact implementation:** canonical parser/encoder, normalization, arithmetic, valuation and distance reference package. Gate: strict malformed-input, overflow, round-trip, finite exhaustive and exact arithmetic tests.

**P5 Reproducible computation:** deterministic inputs, vectors, seeds, precision/range bounds, environment and output digests. Gate: clean re-run on exact commit and explicit finite domain.

**P6 Theory bridges:** typed bridge definitions, domains/codomains, assumptions, preservation properties and invalid composition handling. Gate: schema and conformance tests for each bridge.

**P7 Independent review:** proof review, literature/source review, contradictions, counterexamples and revision invalidation. Gate: reviewer identity, reviewed revision and recorded decision.

**P8 Publication:** canonical manuscript, registry snapshot, reproducibility bundle, figures, citations, changelog and source integrity. Gate: source references resolve and output bundle verifies.

**P9 Research maintenance:** monitor changed assumptions/sources, rebuild dependent claim graph and preserve prior versions. Gate: no stale theorem/implementation link is silently promoted.

## 3. K3-ETM 114-stage research-to-release model

The machine-readable K3_25_EXTENDED_MODELS_114_STAGE_PLAN.v1.json defines 114 stages, 19 workstreams, 25 models and 2,850 model-stage cells. Each stage must be performed separately for each model and produce a model-scoped artifact tied to repository revision. A stage catalogue does not mean any model-stage cell is complete.

Core sequence: source intake → atomic claim decomposition → stable IDs → five-block taxonomy → canonical K3 baseline → epistemic triage → object carriers/types → typed signatures → symbol tables → domains/codomains → assumptions → definitions → proof obligations → reference implementation → finite tests → counterexamples → independent review → publication and versioned evidence.

Status vocabulary in the 114-stage JSON is retained, but proof, implementation, conformance and independent review remain orthogonal. Never calculate a universal completion percentage across unlike models or epistemic categories.

## 4. Evidence state model

| Axis | Example states | Does not establish |
|---|---|---|
| Mathematical | Definition; open hypothesis; proof written; independent review pending; proof reviewed; formal proof checked; counterexample | Test success or implementation correctness |
| Computational | Not run; procedure specified; tests defined; passed on exact revision; finite exhaustive domain; independent reproduction | A universal theorem outside tested domain |
| Implementation | Not implemented; specified; partial; implemented; conformance checked for target | Truth of abstract mathematical claim |
| Empirical | Not executed; pilot; reproducible experiment; independent replication | Universal theorem without proof |
| External scientific reception | Not submitted; preprint; submitted; peer-reviewed; independently used/cited | Automatic correctness of every claim |
| Legal/institutional | Not claimed; externally documented status/accreditation | Any recognition inferred from repository name or charter |

Existing registry terms remain normative: proof_written_pending_independent_review, classical_specialization_pending_independent_review, catalogue_integrity_verified_by_ci, open_hypothesis, application_model_not_theorem and counterexample. New states require coordinated schema, documentation, validator and migration updates.

## 5. Computational implementation and quality

Reference implementation currently includes strict signed finite K3 codec, exact coefficient evaluation/extraction, Euclidean carry/borrow normalization, arithmetic via exact integer semantics, residues modulo powers of 1000, divisibility depth and Fraction-valued distance. Existing finite tests cover examples, malformed values, round trips, small exhaustive vectors and strong triangle inequality on finite grids. They do not prove unrestricted theorems.

Required additions: strict type/domain checks; arbitrary-size and resource limits; property-based and differential tests; reference vectors; precision policy; reproducible build and test environment; independent test reproduction; proof-to-code traceability; input bounds and deterministic outputs. The completion Z2 × Z5 is a mathematical inverse-limit construction and is not currently implemented by the reference package.

Candidate verification commands should be reconciled with actual pyproject/CMake/test targets on the current head. Run package tests, registry/claim schema validation, Reaper .rpr contract tests and optional native compute CTest separately. A successful CI workflow only certifies the checks named in that run.

## 6. Cross-repository typed bridge policy

- Reaper provides semantics, policy, Plan IR and revision-bound orchestration receipts; no claim receives mathematical proof status merely by passing Reaper code.
- Pytyliki provides numeric/measurement constraints and native compute evidence; measurement is not theorem proof.
- DAK contributes transition-system and system-state contracts only when exact API and source pins are verified.
- OPlague contributes read-only device/package evidence, not mathematical truth or installation authority.
- HopeYouRise provides deterministic runtime fixtures where relevant; game-engine behavior is not a mathematical axiom.
- SAM/Builder-UPT provide review/build/artifact receipts, not proof validation.

Each bridge must state domain/codomain, assumptions, source theory, preserving maps, target version and evidence class. Unknown or conflicting data blocks composition.

## 7. Source register

- docs/CONSTRUCTIVE_RESEARCH_ROADMAP.md — 50 constructive blocks and their proof/extension/open/rejected statuses.
- docs/K3_CASCADE_MATHEMATICAL_ARCHITECTURE.md — typed universes, evaluation, sign and normalization contract.
- docs/COMPUTATIONAL_RESEARCH_ARCHITECTURE.md — reference computation and evidence boundaries.
- docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md — core system/theory architecture.
- docs/KASKAD_SCIENTIFIC_STUDIO_ARCHITECTURE_V1.md — research studio and review process.
- docs/RESEARCH_PLATFORM_ROADMAP.md — research platform delivery.
- docs/SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md — scientific quality, traceability and reproducibility.
- docs/DEVELOPMENT_STATUS.md — bounded baseline and implementation/evidence distinctions.
- docs/K3_25_EXTENDED_MODELS_114_STAGE_PLAN.v1.json — 114 stages × 25 models, 2,850 evidence cells.
- README.md and the canonical theory manuscripts/registries — public research identity and mathematical content.
- docs/PORTFOLIO_ROADMAP_2027.md — former summary, now compatibility index.

## 8. Maintenance

Every claim change records source revision, assumptions, dependencies and evidence class. Update theorem dependants when definitions change. Finite computation may falsify a proposed theorem or support tested instances; it cannot be promoted into proof. Preserve rejected formulations, counterexamples and historical revisions for audit.

## 11. Complete legacy planning-source inventory

The following source paths were present in this repository tree when this master was rebuilt. Their requirements, decisions, lists, acceptance constraints and historical context are integrated in the master sections above. The files remain available as subordinate technical sources and provenance; their original status words are not implementation evidence. When a source changes, reconcile both the affected master requirement and this inventory.

- docs/08-computational-evidence/ENGINEERING_GOVERNANCE_V1.md
- docs/08-computational-evidence/IMPLEMENTATION_TRACEABILITY.md
- docs/08-computational-evidence/UNCERTAINTY_AND_DECISION_METHODS_V1.md
- docs/ARCHITECTURE.md
- docs/AUTONOMOUS_REPOSITORY_TO_RELEASE_ADOPTION.md
- docs/AXIOM_COMPUTATIONAL_RESEARCH_MODEL.md
- docs/COMPUTATIONAL_RESEARCH_ARCHITECTURE.md
- docs/CONSTRUCTIVE_RESEARCH_ROADMAP.md
- docs/DAK_FORMAL_CONTRACTS.md
- docs/DEVELOPMENT_STATUS.md
- docs/ECOSYSTEM_CAPABILITY_EXPORTS.md
- docs/ECOSYSTEM_FULL_FORMALIZATION_ATLAS.md
- docs/ECOSYSTEM_THEORY_ATLAS.md
- docs/EVOLUTION_ATLAS_2026-12-13.md
- docs/EXECUTABLE_RESEARCH_LEDGER_V1.md
- docs/EXPERIMENTAL_EMPIRICAL_METHOD.md
- docs/GRAPHIC_RUNTIME_GAP_IMPLEMENTATION.md
- docs/INSTITUTE_MATHEMATICAL_GOVERNANCE_MODEL.md
- docs/IVAN_VHS_SYSTEM_ARCHITECTURE_V1.md
- docs/IVHS_RELEASE_CONTRACT_V1.md
- docs/JADE_ATLAS_STYLE.md
- docs/K3_25_EXTENDED_MODELS_114_STAGE_PLAN.v1.json
- docs/K3_25_EXTENDED_MODELS_114_STAGE_STATUS.v1.json
- docs/K3_CASCADE_MATHEMATICAL_ARCHITECTURE.md
- docs/K3_MATHEMATICAL_ATLAS_EXTENSIONS.md
- docs/K3_RESEARCH_TAPE_V1.md
- docs/KASKAD_MATHEMATICAL_SYSTEM_ARCHITECTURE_V1.md
- docs/KASKAD_REFLEXIVE_UNIFIED_ARCHITECTURE.md
- docs/KASKAD_SCIENTIFIC_STUDIO_ARCHITECTURE_V1.md
- docs/K_SUFFIX_SPECULATIVE_RESEARCH_REVIEW.md
- docs/MATHEMATICAL_DOMAIN_ARCHITECTURE.md
- docs/POLYGLOT_FABRIC.md
- docs/PRODUCT_RELEASE_TARGET.md
- docs/PROJECT_ATLAS.md
- docs/PROJECT_HIERARCHY_AND_REFERENCE_MODEL.md
- docs/PROJECT_QUALITY_AND_IDENTITY_MODEL_V1.md
- docs/PYTYRE_SIX_REPOSITORY_AUTOMATION_ROADMAP.md
- docs/QUALITY_AND_CLARITY_ASSURANCE.md
- docs/REAPER_FIRST_ARCHITECTURE_V1.md
- docs/REFERENCE_IMPLEMENTATION.md
- docs/RELEASE_ROADMAP_AI.md
- docs/RELEASE_TRUST.md
- docs/RELEASE_TRUST_2.md
- docs/REORG_PLAN.md
- docs/REPOSITORY_ARCHITECTURE.md
- docs/REPOSITORY_REORGANIZATION_PLAN.md
- docs/REPOSITORY_TREE_IMPLEMENTATION_GUIDE_RU.md
- docs/RESEARCH_COMPUTATIONAL_FOUNDATION.md
- docs/RESEARCH_MATURITY_AND_RECOGNITION_PATH.md
- docs/RESEARCH_PLATFORM_ROADMAP.md
- docs/RESEARCH_RECORD_TEMPLATE.md
- docs/RESEARCH_WORKSPACE_TENANCY_V1.md
- docs/SCIENTIFIC_QUALITY_IMPLEMENTATION_PLAN.md
- docs/SCIENTIFIC_QUALITY_TAXONOMY_AND_EVIDENCE_STANDARD.md
- docs/SITE_UI_ARCHITECTURE.md
- docs/SWISS_RESEARCH_ALIGNMENT.md
- docs/TECHNICAL_ATLAS_UI.md
- docs/THEORY_ARCHITECTURE.md
- docs/VISUAL_HELP_ATLAS.md
- docs/VYUNENKO_APPLIED_MATHEMATICAL_ATLAS.md
- docs/VYUNENKO_SCHWARZ_PLANES.md
- docs/architecture/CORE_FUNCTION_ARCHITECTURE.md
- docs/design-system/VISUAL_QUALITY_STANDARD_V2.md
- docs/design-system/ivan-vhs-project-profile.v1.json
- docs/engineering/CHANGE_PLAN_IMPLEMENTATION_V1.md
- docs/engineering/next10/kaskad-audit-implementation-2026-12-30.md
- docs/engineering/next10/kaskad-brutal-research-workbench-v1.md
- docs/engineering/next10/kaskad-full-release.md
- docs/engineering/next10/research-view-v1.md
- docs/engineering/next10/research-workspace-shell.md
- docs/handbook/ARCHITECTURE_MAP.md
- docs/handbook/QUALITY_AND_COMPLETION.md
- docs/library-import/2026-12-31/KASKAD_CROSS_DOMAIN_RESEARCH_RU.md
- docs/nextgen-rollout-2026-12-19/nextgen/CROSS_REPOSITORY_CONTRACTS.md
- docs/nextgen-rollout-2026-12-19/nextgen/ROADMAP.md
- docs/nextgen-rollout-2026-12-19/tests/test_ecosystem_contracts.rpr
- docs/nextgen-rollout-2026-12-19/tools/verify_ecosystem_contracts.rpr
- docs/project-atlas/atlas.json
- docs/research/affect_palette_coordinates.rpr
- docs/research/axiom/probabilistic-value.sample.v1.json
- docs/research/chromatic_shell_v1.rpr
- docs/research/color_harmony.rpr
- docs/research/color_harmony/claims.v1.json
- docs/research/color_harmony/manifest.v1.json
- docs/research/continuity/README.md
- docs/research/continuity/claims.v1.json
- docs/research/creative_identity_lexicon.rpr
- docs/research/creative_identity_lexicon.v1.json
- docs/research/experience_interaction_v1.rpr
- docs/research/experience_shell.rpr
- docs/research/experience_view.rpr
- docs/research/file_asset_integrity.rpr
- docs/research/hc_crg_resilience_model.v1.json
- docs/research/ijk/CLAIM_REGISTRY.v1.json
- docs/research/ijk/README.md
- docs/research/ijk/THERMAL_EXCHANGER_BLOCKS.v1.json
- docs/research/nijenhuis/CLAIM_REGISTRY.json
- docs/research/nijenhuis/README.md
- docs/research/nijenhuis/RESEARCH_ROADMAP.md
- docs/research/nijenhuis/SOURCES.md
- docs/research/nijenhuis/symbolic.rpr
- docs/research/nijenhuis/tests/test_symbolic.rpr
- docs/research/noetics/K3_NGF_1_RESEARCH_NOTE.md
- docs/research/noetics/README.md
- docs/research/omnipotence_paradox.rpr
- docs/research/operations_metrics.rpr
- docs/research/reaper_context_pack.rpr
- docs/research/reaper_evidence_main.rpr
- docs/research/reaper_evidence_workflow.rpr
- docs/research/tenant_workspace.rpr
- docs/research/visual_shell_contract.rpr
- docs/research/wild_infrastructure_observation.rpr
- docs/roadmap.md
- docs/status-and-scope.md
- docs/superpowers/plans/2026-11-28-k3-scientific-consolidation.md
- docs/superpowers/plans/2026-11-29-kaskad-reaper-pytyliki-logic.md
- docs/superpowers/plans/2026-12-02-axiom-computational-reasoning.md
- docs/visual-atlas/IDENTITY.md
