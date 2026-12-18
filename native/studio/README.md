# Kaskad Studio — native desktop research environment

Kaskad Studio is a native Windows x64 desktop application implemented in C11, Win32 controls and RichEdit/GDI. It operates directly on a selected local Kaskad checkout. It is not a browser wrapper, web application, Python GUI or second mathematical runtime.

## Workspace

- **Research navigation:** foundations, K3 theory, algebra/topology, classical crosswalks, proofs, open problems, counterexamples, applied models, computational evidence, research tracks, schemas, tests/vectors, native tools, integrations, and CI/workflows.
- **Repository Explorer:** bounded recursive inventory of supported source/text files, stable relative paths, section filters and explicit local-root selection.
- **Native Editor:** UTF-8 source editing for Markdown, .rpr, JSON, C/C++, Python, YAML, TOML, shell, PowerShell, TypeScript/JavaScript and other catalogue formats. Open is read-only until explicit Save/Save As. Save writes a same-directory temporary file, flushes it and atomically replaces the destination.
- **Corpus Search:** multi-file full-text search through Kaskad's existing C11 kaskad_search_file engine. Results retain source paths and line numbers.
- **Native Function Registry:** displays actual fa_registry entries, maturity, routes, entry points, execution availability and boundaries.
- **Git workflow:** status, working-tree and staged diff, recent log, branches, stage/unstage the current repository file, commit staged changes, create/switch branches, fetch/prune, fast-forward-only pull and push.
- **Native build/test:** explicitly selected CMake/CTest executables; configure Windows x64, build Studio or all native repository targets, and run Studio or whole-repository CTest suites.
- **Peer Services:** explicit local executable links for Reaper, Pytyliki, Git, CMake and CTest, saved under the current Windows user's application settings.

## Build on Windows x64

Requires Visual Studio Build Tools with the C/C++ workload, Windows SDK and CMake.

~~~powershell
cmake -S . -B build/native -A x64
cmake --build build/native --config Release --parallel 2
ctest --test-dir build/native -C Release --output-on-failure
cmake --install build/native --config Release --prefix dist/kaskad-studio
~~~

The installed executable is dist/kaskad-studio/kaskad_studio.exe.

The GitHub Actions workflow **Kaskad Studio Native Desktop** performs the same Windows x64 build, runs all CTest suites, installs the app and uploads Kaskad-Studio-windows-x64.zip as a 30-day workflow artifact.

## Portable C11 tests

On Linux, CMake builds the portable Studio catalogue and repository-policy tests. It does not replace the Win32 desktop target with a browser or Python GUI.

~~~sh
cmake -S . -B build/native -DCMAKE_BUILD_TYPE=Release
cmake --build build/native --parallel
ctest --test-dir build/native --output-on-failure
~~~

## Peer setup

Start Studio, choose **Peer Services**, and attach each executable from a trusted local installation:

| Tool | Executable | Supported operations |
|---|---|---|
| Reaper | reaper-c.exe | Version, native capabilities, token catalogue, bounded scalar i64 evaluation |
| Pytyliki | pytyliki-workbench-cli.exe | Read-only host profile and bounded measurement suite |
| Pytyliki K3 | pytyliki-k3.exe | Strict parse/format/add/subtract/multiply for signed int64 |
| Git | git.exe | Fixed local repository workflow and explicitly confirmed remote operations |
| CMake | cmake.exe | Native x64 configure and Studio/all-target builds |
| CTest | ctest.exe | Studio or whole-repository native test suites |

Peer commands run asynchronously with fixed argument allowlists, timeouts and a bounded captured output file. There is no arbitrary shell-command field, PATH search or automatic download. Git commits may run configured hooks; remote operations require confirmation.

## Ownership and mathematical boundaries

Kaskad's canonical documents, .rpr sources, claim registries, JSON schemas and reference vectors remain authoritative. Reaper owns .rpr grammar and language semantics. Pytyliki contributes independent bounded native verification tools.

Studio does not claim to provide:

- a complete native .rpr compiler or general .rpr program executor;
- an arbitrary-precision native K3 implementation;
- a proof kernel, formal theorem verifier or complete claim-graph engine;
- a complete symbolic CAS or independent academic proof review;
- automatic migration of all existing Python/JavaScript legacy components.

The Reaper C17 scalar tool is not a full .rpr checker. The Pytyliki K3 CLI is signed-int64 only; it is not arbitrary precision, PAD/RAW or the full Kaskad corpus. Host measurements are empirical evidence, not mathematical proof. The native function catalogue enables only actions backed by an actual C handler.

## Safety and limits

- Repository inventory: maximum 4096 source records and recursion depth 16.
- Editor: maximum 4 MiB per file; rejects invalid UTF-8 and binary/embedded-NUL data.
- Generated/dependency directories such as .git, build, node_modules and Python caches are excluded. Reparse points are not traversed.
- Corpus Search reuses the existing bounded C11 API: one file at a time, query size up to 256 UTF-8 bytes and capped stored hits.
- Git stage/unstage are limited to the current repository-owned file. Branch names and commit messages are validated. Fetch/pull/push require confirmation.
- Opening a source never executes it. Editor coloring is lexical only, and UI state does not alter mathematical claim status.
