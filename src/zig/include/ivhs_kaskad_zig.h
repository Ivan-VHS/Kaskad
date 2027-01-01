#ifndef IVHS_KASKAD_ZIG_H
#define IVHS_KASKAD_ZIG_H
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
/* ABI v1: 0 success, 1 null output, 2 overflow. */
uint32_t ivhs_kaskad_zig_abi_version(void);
uint8_t ivhs_kaskad_checked_mul_add_u64(uint64_t a, uint64_t b, uint64_t c, uint64_t *out);
#ifdef __cplusplus
}
#endif
#endif
