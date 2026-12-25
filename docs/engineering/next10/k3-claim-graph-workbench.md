# Kaskad claim graph native workbench — NEXT-10

**Goal:** deliver a native, read-only graph navigator for the canonical K3 claim dependency artifact without changing mathematical claims or turning Kaskad into a proof assistant.

**Known:** the checked-in graph declares 147 nodes and 174 dependency references; its edge convention is from=dependency, to=dependent; every edge uses `registry_dependency_reference`. The Windows research workbench is an existing Win32/GDI application.
**Inferred:** a searchable claim list, direct-neighbour canvas and inspector provide a useful first slice.
**Unknown:** Windows/MSVC runtime behavior until the Windows CI job builds the new window.

| # | Stage / outcome | Evidence gate | Risk / fallback | Confidence | Status |
|---|---|---|---|---|---|
| 1 | Confirm graph, Win32 owner and repository boundaries | inspect AGENTS, catalog, graph schema, native workbench and workflows | keep source records untouched | High | Verified |
| 2 | Define Reaper view-model contract | Reaper module defines node/edge shape, bounds and non-promotion boundary | no graph execution semantics | High | Implemented |
| 3 | Add bounded graph decoding adapter | strict warning build; bounded bytes/tokens; schema and endpoint safety | reject unknown/oversized input | Medium | Implemented; local compile checked |
| 4 | Add graph Library entry and native window | click opens separate owner window from first source entry | existing document workbench remains available | Medium | Implemented; Windows build pending |
| 5 | Add search, claim selection and neighbour navigation | ID/status/source filtering; card hit testing | display only bounded direct neighbourhood | Medium | Implemented; Windows runtime pending |
| 6 | Add status, source and integrity views | values originate in graph artifact and parser | label recorded status without interpretation | Medium | Implemented; Windows runtime pending |
| 7 | Add Reaper contract regression fixtures | Reaper host executes `tests/claim_graph_view_checks.rpr` | host not available in this task | Medium | Added; NOT RUN |
| 8 | Run portable build and existing CTest suites | repository CI Linux job | remote checkout not available locally | Medium | Pending CI |
| 9 | Run Windows MSVC GUI build and live-window smoke | Windows workflow / actual HWND session | no Windows compiler in current host | Medium | Pending CI |
| 10 | Review diff, docs, PR and CI result | inspect all changed files; report exact commit and workflow state | do not merge without requested authorization | High | In progress |

## Acceptance boundary

- No source registry, theorem, axiom, definition, proof or evidence status is edited.
- The visible edge label remains the exact registry relation.
- The graph view cannot promote a claim or represent finite checks as mathematical proof.
- Windows GUI verification is reported only after the Windows workflow runs.
