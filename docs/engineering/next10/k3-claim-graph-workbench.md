# Kaskad claim graph Reaper scene — NEXT-10

**Goal:** deliver a project-native, read-only claim-graph view model and 16:9 semantic UI scene while preserving Kaskad's mathematics-first scope and the Reaper/Pytyliki implementation boundary.

**Known:** the checked-in canonical graph currently declares 147 nodes, 174 registry dependency references and seven evidence-status categories. The edge convention is `from = dependency`, `to = dependent`; the only relation is `registry_dependency_reference`. The generic Reaper Native UI Scene contract is semantic: an explicitly selected native host owns pixels, window-system access and device capabilities.
**Inferred:** a graph canvas, search/navigation, exact inspector, source list and integrity view are the most useful first UI slice.
**Unknown:** whether a deployed native host can render this new scene and load the canonical graph file; no such host adapter was verified in this task.

| # | Stage / outcome | Evidence gate | Risk / fallback | Confidence | Status |
|---|---|---|---|---|---|
| 1 | Inspect Kaskad architecture, language policy, graph artifact and UI scene framework | review AGENTS, native language boundary, graph JSON and native UI scene contract | do not add C/Python/JS product code | High | Verified |
| 2 | Define bounded Reaper view-model contract | node/edge schema, uniqueness, endpoint, relation and topological checks | reject unknown relation semantics | High | Implemented |
| 3 | Add search, filtering, status counts and source deduplication | record-backed deterministic functions | preserve exact stored status strings | Medium | Implemented; Reaper runtime check pending |
| 4 | Add direct dependency/dependent navigation and selected-claim inspector | exact edge direction and topological rank | no inferred proof judgement | Medium | Implemented; Reaper runtime check pending |
| 5 | Define 16:9 semantic UI scene | framework scene validator; unique focus order; registered action IDs; explicit capability checks | no claim of pixel rendering without host | High | Implemented |
| 6 | Define appearance/geometry contract | 16:9, 4 px rhythm, 44 px target, dark chrome, light canvas, signal-yellow selection | native host must map semantic tokens | High | Implemented |
| 7 | Add Reaper regression suite | invalid IDs, endpoints, relations, cycles, filters, neighbors, inspector, responsive layout and action gates | cannot execute locally without Reaper runtime | Medium | Added; CI pending |
| 8 | Add pinned Reaper CI workflow | parser/type checks plus reference and VM execution | report exact workflow result | Medium | Added; CI pending |
| 9 | Bind canonical JSON source to a native host | read-only JSON adapter; data bindings for nodes/edges/order; host renders scene | host selection and API are currently unknown | Medium | Pending; not claimed |
| 10 | Run host-level visual/accessibility and release checks | Windows/macOS/Linux host smoke, keyboard/focus/DPI/reduced-motion and 16:9 screenshot | do not package a non-running mock | Medium | Pending |

## Acceptance boundary

- Mathematical sources, theorem records, proof references and evidence statuses remain unmodified.
- `registry_dependency_reference` remains the literal visible edge meaning; `from` is the dependency and `to` is the dependent.
- Structural DAG validation is not theorem proof or proof review.
- The Reaper scene is a semantic UI description until a native renderer and graph-source adapter are connected.
- Windows/C11 Workbench sources remain unchanged; this change adds Reaper-native view and scene sources only.
