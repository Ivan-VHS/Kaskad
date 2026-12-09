# Kaskad Studio — Native Desktop

Kaskad Studio is a native Windows application built with C++17, Win32 controls and GDI. It has no embedded web browser, WebView, JavaScript or Python UI runtime.

## Build

From the Kaskad repository root on Windows with Visual Studio 2022 and CMake:

```powershell
cmake -S . -B build/studio -A x64
cmake --build build/studio --config Release --target kaskad_studio
ctest --test-dir build/studio/native/studio -C Release --output-on-failure
```

The executable is generated at `build/studio/native/studio/Release/kaskad_studio.exe`.

On non-Windows hosts, CMake builds the portable C++17 catalog/search core and its tests, but does not create a non-native substitute for the Win32 application.

## Local integrations

Use WORKSPACE to select the parent folder containing the local Ivan-VHS checkouts. LINK REPO attaches one repository folder when checkouts are stored separately. A linked checkout must already exist and contain `.git` metadata; Studio does not clone or fetch remote repositories.

The repository selector exposes Kaskad, Reaper, Pytyliki, DAK, VentuSample, OPlague, Ynifed and MEMENTO. CONFIGURE, BUILD and TEST call each upstream repository's CMake or Cargo profile. Git status is read-only.

REAPER TOOLS runs the built `reaper-c.exe` version, C17 capabilities and framework catalog. PYTYLIKI PROFILE runs the existing read-only native profile CLI. The K3 command panel invokes `pytyliki-k3.exe` for add/subtract/multiply. Its signed-int64 domain is a bounded independent cross-check, not arbitrary-precision Kaskad semantics or a theorem prover.

## Search, source and evidence

- Source discovery supports .rpr/.ka, Markdown, JSON, C/C++, YAML, TOML, CMake, shell and PowerShell text sources.
- The explorer skips VCS, build, dependency, cache and generated output folders.
- Files above 4 MiB are not enumerated; the editor accepts UTF-8 files up to 1 MiB.
- SAVE is explicit and atomic, and is enabled only for files inside the currently selected linked checkout.
- Workspace search reuses Kaskad's native C11 single-file search contract; it scans at most 5,000 source files and stores at most 250 hits.
- Search is offline and does not index binary files, build outputs or external network content.

## Scientific and product boundaries

Kaskad documents and claim records remain authoritative. Reaper owns language semantics and compiler/runtime behaviour. Pytyliki owns its native bounded validators and computational kernels. Finite computation remains computational evidence only. A passing software test, bounded calculation or CLI exit status is never promoted to proof status by Studio.

See [Kaskad Native Studio v1](../../docs/KASKAD_STUDIO_NATIVE_V1.md) for the repository integration matrix, exact upstream profiles and unavailable capabilities.
