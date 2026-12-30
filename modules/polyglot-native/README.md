# Polyglot Native — IVHS ABI v1

A C11 native module host for combining independently implemented language components in one process.

## Scope in this repository

Kaskad: мост подходит для изолированных вычислительных kernels и воспроизводимых адаптеров. Конечный вычислительный тест остаётся вычислительным свидетельством, а не математическим доказательством; фиксируйте входы, версию backend и хеш результата.

## Included

- Versioned C ABI and fixed-layout values: null, bool, i64, u64, f64, byte views and opaque handles.
- Static module registration and opt-in loading of native libraries (`.dll`, `.so`, `.dylib`) through Reaper's shared SHA-256-pinned loader.
- Function registry, argument-count validation and structured error codes.
- Stable plugin entry point: `ivhs_polyglot_plugin_v1`.
- CMake target and smoke test for registration, loading, dispatch, arity validation and unload.

This is an interop substrate, **not a universal compiler**. A language participates directly when it can emit the documented C ABI or provide a native shim. Languages that normally depend on an interpreter or managed VM keep that runtime unless a separately qualified AOT toolchain removes the dependency.

## Build

```sh
cmake -S modules/polyglot-native -B build/polyglot-native
cmake --build build/polyglot-native --config Release
ctest --test-dir build/polyglot-native --output-on-failure
```

The default standalone configuration allows static registration only. Dynamic module loading is rejected unless the same Reaper native loader sources are explicitly supplied:

```sh
cmake -S modules/polyglot-native -B build/polyglot-native \
  -DIVHS_POLYGLOT_REAPER_SOURCE_DIR=/path/to/Reaper
cmake --build build/polyglot-native --config Release
ctest --test-dir build/polyglot-native --output-on-failure
```

A plugin exports `IVHS_PLUGIN_EXPORT const ivhs_module *ivhs_polyglot_plugin_v1(void)`. Its descriptor and function table must remain valid while loaded. Set the magic, ABI version and struct size from the header. Module and function names must be unique. The pinned load API requires an absolute UTF-8 path and a 64-character lowercase SHA-256 pin: `ivhs_load_module_pinned(context, path, expected_sha256, error)`. Wrong hashes are rejected before the module is loaded. The original v1 `ivhs_load_module(context, path, error)` symbol remains for source/ABI compatibility but always rejects unpinned loads.

C/C++ can use the ABI directly (`extern "C"` for C++). Rust, Zig and Fortran can expose a C ABI. Swift and Objective-C use a C-callable shim. Go typically uses cgo and retains the Go runtime. Python uses a CPython extension/ctypes/CFFI; Java/Kotlin use JNI; JavaScript/TypeScript use Node-API; C# uses P/Invoke or a separately qualified NativeAOT export; Lua, PHP, Ruby, Haskell and Erlang use their extension/FFI mechanisms and retain their normal runtime where applicable. D, Nim, Crystal, Odin, Pascal and Ada require compiler/target qualification. Shell and esoteric languages default to a process boundary.

A language listed here is an integration route, not a claim that its adapter is already implemented or certified. Qualification requires a build, load, invocation, ABI rejection and lifetime/error tests on each claimed target.

## Safety and lifetime

- Byte values are borrowed pointer/length views. Inputs live through the call; returned bytes must remain valid until the next call into that module or unload.
- Opaque handles require an agreed type ID and ownership contract.
- ABI v1 requires `flags == 0`.
- A context is not thread-safe: serialize access or use one context per thread.
- Native plugins run with host-process privileges. Load only trusted libraries. SHA-256 pins bytes but do not establish publisher identity or sandbox native code.
- Dynamic loading is disabled in a standalone build without the Reaper loader; there is no fallback to direct `LoadLibrary` or `dlopen`. The legacy unpinned entrypoint is retained only as a fail-closed compatibility shim.
- Callers must serialize calls against module unload and keep all borrowed buffers alive for the duration of each callback.

The module does not compile languages, marshal arbitrary object graphs, sandbox native code, provide distributed RPC or promise zero-runtime support for every language.
