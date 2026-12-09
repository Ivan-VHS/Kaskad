# Kaskad Studio — native desktop research environment

Kaskad Studio is a native Windows desktop application written in C11 and Win32. It is a workspace over the complete local Kaskad repository, not a browser wrapper and not a separate mathematical runtime.

## Product surfaces

- **Repository Explorer:** bounded recursive source inventory, stable navigation by research area, and no traversal through reparse points or generated dependency/build trees.
- **Native Editor:** UTF-8 document editing for the repository's existing source formats, explicit save/save-as and unsaved-change protection.
- **Corpus Search:** multi-file full-text search built on Kaskad's existing native C11 search engine, with file/line provenance.
- **Theory / Claims / Proofs / Counterexamples / Evidence:** direct access to canonical records and registries. The editor displays source records; it does not invent or promote mathematical statuses.
- **Native Tool Registry:** actual Kaskad C11 function registry and locally connected C actions.
- **Peer Services:** explicit local executable adapters for Reaper's native C17 tool and Pytyliki's native C11 workbench and bounded K3 CLI.

## Repository and data ownership

Kaskad documents, .rpr mathematical source, JSON registries, schemas and reference vectors remain authoritative. Reaper owns .rpr grammar, source semantics and the mathematical language frontend. Pytyliki owns bounded native verification primitives and the independently implemented signed-int64 K3 arithmetic subset.

The Studio shell does not implement an alternative .rpr parser, K3 arithmetic engine, claim-graph semantics or proof checker. All peer services are optional and use explicit executable paths selected by the user. No automatic downloads, PATH probing, network calls or arbitrary shell command field is provided.

## Peer integrations

| Peer | Actual callable operations | Qualification |
|---|---|---|
| Reaper reaper-c | version, native capability inventory, token catalogue, scalar i64 expression evaluation | The C17 native runtime supports a bounded subset; it is not full .rpr program execution or the reference runtime |
| Pytyliki pytyliki-workbench-cli | read-only processor profile and bounded measurement suite | Measurements describe this host and that run; they do not alter hardware |
| Pytyliki pytyliki-k3 | parse, format, add, subtract and multiply strict canonical K3 values | Signed int64 only; not arbitrary precision, PAD/RAW or the full Kaskad mathematical corpus |

The bridge uses fixed operation allowlists, explicit executable paths, a bounded process lifetime and a bounded output file. It does not execute source files or commands supplied as shell text.

## Build

From a Windows checkout with CMake and MSVC:

    cmake -S . -B build/native -A x64
    cmake --build build/native --config Release --target kaskad_studio
    ctest --test-dir build/native/native/studio -C Release --output-on-failure

On Linux, the portable Studio catalog and repository safety-contract tests are built, while the Win32 desktop executable is not substituted with a web or Python GUI:

    cmake -S . -B build/native -DCMAKE_BUILD_TYPE=Release
    cmake --build build/native --parallel
    ctest --test-dir build/native/native/studio --output-on-failure

## Local peer setup

Start Studio, open Peer Services, and explicitly attach the executable from each trusted local checkout/build output:

- Reaper: reaper-c.exe (C17 native scalar tool).
- Pytyliki: pytyliki-workbench-cli.exe.
- Pytyliki K3: pytyliki-k3.exe.

Selections are stored in the current Windows user's application settings. The application does not search the computer for peer repositories or download dependencies.

The Python reference runtime and the JavaScript validators currently retained by the Kaskad migration inventory are not silently invoked by Studio. Their replacement by Reaper/Pytyliki remains a separate native-language migration obligation.

## Trust and research boundaries

- Opening a repository does not execute its content.
- Search reads only listed text-source files and returns exact source paths and line numbers.
- Save operations are explicit and atomic; no background repository mutation occurs.
- Peer commands are fixed, allowlisted operations with time and output limits.
- Reaper token inspection is not represented as semantic validation of an entire program.
- Pytyliki measurements are local empirical evidence; they are not proof of a mathematical claim.
- The current peer adapters do not implement a proof assistant, full symbolic CAS, general .rpr execution, claim-graph verifier or native repository-wide migration validator.
