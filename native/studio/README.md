# Kaskad Studio — Native Desktop

Kaskad Studio is a native Windows application built with C++17, Win32 controls and GDI. It has no embedded web browser, WebView, JavaScript or Python UI runtime.

## Build

From the Kaskad repository root on Windows with Visual Studio 2022 and CMake 3.16+. Kaskad Exact arithmetic and Kaskad reference tests require Python 3.11+; Reaper reference CLI actions require that checkout's supported Python interpreter/package. Use CMake 3.21+ when building the DAK or VentuSample companion checkouts; OPlague requires Rust 1.85+.

```powershell
cmake -S . -B build/studio -A x64
cmake --build build/studio --config Release --target kaskad_studio
ctest --test-dir build/studio/native/studio -C Release --output-on-failure
```

The executable is generated at `build/studio/native/studio/Release/kaskad_studio.exe`.

On non-Windows hosts, CMake builds the portable C++17 catalog/search core and its tests, but does not create a non-native substitute for the Win32 application.

## Local integrations

Use WORKSPACE to select the parent folder containing the local Ivan-VHS checkouts. LINK REPO attaches one repository folder when checkouts are stored separately. A linked checkout must already exist and contain `.git` metadata. Studio does not clone automatically; remote fetch is an explicit command-deck action.

The repository selector exposes Kaskad, Reaper, Pytyliki, DAK, VentuSample, OPlague, Ynifed and MEMENTO. CONFIGURE, BUILD and TEST call each upstream repository's CMake or Cargo profile. The Git command deck can inspect status/branches/diffs/history, create a branch or switch to an existing one, stage all changes and commit, fetch/prune, fast-forward-only pull and push the current branch. Commit, pull and push require explicit confirmation; force-push and arbitrary shell execution are not exposed.

REAPER TOOLS runs the built `reaper-c.exe` version, C17 capabilities, framework catalog and source tokens, plus Reaper's read-only token/plugin/product/embedded-target/language/architecture/ecosystem catalogs. REAPER CHECK performs the Reaper reference static check for a selected saved `.rpr` without execution. REAPER RUN requires explicit confirmation and executes the source through the repository-owned reference runtime under step/item/text/heap/resource limits. PYTYLIKI PROFILE runs the read-only host profile and a three-repeat bounded CPU/memory suite. The K3 panel has two explicitly separate engines: KASKAD EXACT invokes the official `kaskad_k3` package (`add`, `subtract`, `multiply`, `parse_k3`) through Python 3.11+ for arbitrary-precision finite K3 arithmetic; PYTYLIKI BOUNDED invokes `pytyliki-k3.exe` for an independent strict-canonical signed-int64 cross-check. The latter is not arbitrary-precision Kaskad semantics. Neither engine is a theorem prover.

## Search, source and evidence

- Source discovery supports `.rpr`/`.ka`, Markdown, JSON, C/C++, Rust, Swift, Assembly, XML/HTML/CSS, Python/JavaScript/TypeScript legacy sources, YAML/TOML, CMake, shell and PowerShell text sources.
- The explorer skips VCS, build, dependency, cache and generated output folders.
- Files above 4 MiB are not enumerated; the editor accepts UTF-8 files up to 1 MiB.
- Files outside the selected linked checkout are opened read-only; SAVE is explicit and atomic, and is enabled only for files inside that checkout.
- Workspace search reuses Kaskad's native C11 single-file search contract; it scans at most 5,000 source files and stores at most 250 hits.
- Search is offline and does not index binary files, build outputs or external network content.

## Scientific and product boundaries

Kaskad documents and claim records remain authoritative. Reaper owns language semantics and compiler/runtime behaviour. Pytyliki owns its native bounded validators and computational kernels. Finite computation remains computational evidence only. A passing software test, bounded calculation or CLI exit status is never promoted to proof status by Studio.

Kaskad's own Configure/Build/Test action uses `build/studio-workspace`, not the directory containing the running Studio executable. Kaskad BUILD compiles the Python source/test trees and Kaskad TEST runs the full Python unittest suite alongside native CTest. Pytyliki's focused K3 test action uses the separate `build/studio-tests` directory. See [Kaskad Native Studio v1](../../docs/KASKAD_STUDIO_NATIVE_V1.md) for the repository integration matrix, exact upstream profiles and unavailable capabilities.
