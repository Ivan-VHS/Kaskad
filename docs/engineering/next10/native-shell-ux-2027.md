# Native Shell UX 2027 — NEXT-10

## Outcome
Improve the existing Tk K3 arithmetic workbench and the separate native Win32 Research Workbench / Function Access utilities with larger targets, visible focus, keyboard-first navigation and clear section hierarchy. Preserve exact arithmetic bounds, selected-file read-only research and connected-handler capability gates.

## Known / Inferred / Unknown
- **Known:** Kaskad has an active Windows-only C11 Research Workbench, a separate Function Access GUI, and portable catalog/registry/search tests. Research files and proof records remain authoritative.
- **Inferred:** Keyboard shortcuts and better target sizing improve navigation without requiring a new UI framework or changing mathematical source material.
- **Unknown:** Actual Windows DPI, RichEdit fallback and keyboard focus require Windows CI and desktop verification.

## Ten stages

| # | Stage / outcome | Dependency and reason | Acceptance evidence | Risk / contingency | Confidence | Status |
|---:|---|---|---|---|---|---|
| 1 | Inventory Win32 targets and mathematical safety boundary | Establish actual active tools and no-mutation rules | CMake, docs and Win32 sources inspected | Do not edit axioms/proofs/claim status | High | Complete |
| 2 | Improve Research Workbench search/action target sizes | Search and file actions are the frequent path | DPI-scaled 44px controls and taller Library rows | Preserve adaptive Inspector hiding | High | Implemented |
| 3 | Add Research Workbench keyboard accelerators | Improve navigation without new commands | F5, Ctrl+F, Ctrl+O and Escape routes | Search remains selected-file-only | High | Implemented |
| 4 | Improve Function Access zone hierarchy | Make registry purpose and capability boundary scannable | Search, Matches and route/maturity/boundary labels | Never enable unconnected actions | High | Implemented |
| 5 | Add Function Access keyboard paths | Reuse existing action dispatch | F5 and Ctrl+Enter invoke selected connected C handler; Ctrl+F/Escape operate search | Preserve registry gate | High | Implemented |
| 6 | Harden native accelerator lifecycle | Avoid resource/message-loop errors | Accelerator released and GetMessage failure handled | Verify under Windows message pump | High | Implemented |
| 7 | Update workbench and Function Access documentation | Keep operational contracts accurate | Docs explain shortcuts, target sizing and limits | No claim that computation is proof | High | Implemented |
| 8 | Run portable C11 library/tests | Verify independent portable components | CMake/CTest on non-Windows host | Not run in this environment | Medium | Ready |
| 9 | Build and smoke-test Windows GUI targets | Win32-only compilation and input routes need Windows | Windows CI build and manual smoke | Needs Windows runner | High | Pending |
| 10 | Resolve CI/review findings | Delivery gate | Green CI, resolved reviews and preserved provenance | Keep changes narrow | Medium | Pending |
