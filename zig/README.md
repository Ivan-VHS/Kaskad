# Kaskad Zig exact arithmetic

This module supplies a no-allocation exact `u64` multiply-add primitive for
numeric kernels. Overflow is rejected before writing the output; no floating
point approximation is introduced. Kaskad's reference mathematics and
higher-level Python/C implementations remain authoritative.

Compiler: Zig 0.17.1 (stable). Run `zig fmt --check build.zig src/root.zig`,
`zig build test` and `zig build`. The static archive is emitted to
`zig-out/lib`; use `include/ivhs_kaskad_zig.h` for the C ABI.
