const std = @import("std");

export fn ivhs_kaskad_zig_abi_version() callconv(.c) u32 {
    return 1;
}

/// Computes a*b+c with exact u64 arithmetic.
/// Status: 0 success, 1 null output, 2 overflow.
export fn ivhs_kaskad_checked_mul_add_u64(
    a: u64,
    b: u64,
    c: u64,
    out: ?*u64,
) callconv(.c) u8 {
    const destination = out orelse return 1;
    const maximum = std.math.maxInt(u64);
    if (a != 0 and b > maximum / a) return 2;
    const product = a * b;
    if (c > maximum - product) return 2;
    destination.* = product + c;
    return 0;
}

test "checked multiply-add keeps exact integer results" {
    var result: u64 = 0;
    try std.testing.expectEqual(@as(u8, 0), ivhs_kaskad_checked_mul_add_u64(7, 9, 4, &result));
    try std.testing.expectEqual(@as(u64, 67), result);
}

test "checked multiply-add rejects both overflow stages" {
    var result: u64 = 0;
    try std.testing.expectEqual(@as(u8, 2), ivhs_kaskad_checked_mul_add_u64(std.math.maxInt(u64), 2, 0, &result));
    try std.testing.expectEqual(@as(u8, 2), ivhs_kaskad_checked_mul_add_u64(1, 1, std.math.maxInt(u64), &result));
    try std.testing.expectEqual(@as(u8, 1), ivhs_kaskad_checked_mul_add_u64(1, 1, 1, null));
}
