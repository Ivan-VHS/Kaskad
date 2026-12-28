# Native UI migration — Kaskad

**Branch:** `native-ui/migration-20261228`  
**Inventory:** 4 HTML, 16 CSS, 25 JavaScript files.

## HTML entry points

- `PROJECT_ATLAS.html`
- `control-center/index.html`
- `mini-apps/index.html`
- `site/index.html`

## Native destination

- **C11 / Win32:** use the existing `native/research_workbench/` target and `kaskad_workbench_catalog` as the native research workspace.
- **Portable core:** maintain the catalog and research-search logic as portable C11 libraries; Win32 remains a thin presentation layer.
- **Scientific content:** canonical mathematical statements, proofs, crosswalks and citations belong in Markdown/LaTeX and machine-readable evidence files, not in interactive HTML-only pages.

## Acceptance criteria

The native workbench must retain source selection, search, document inspection, results, draft saving, bounded file reads and explicit error reporting. Portable catalog tests must pass independently of the Win32 GUI build. No WebView/HTML rendering is permitted in the shipped workbench.

**Status:** native C11/Win32 research-workbench target verified; site and catalogue surfaces remain to be migrated or reduced to documentation.
