#include "kaskad/k3.h"
#include "ivhs_kaskad_zig.h"

#include <string.h>

int main(void) {
    uint64_t result = 0u;
    k3_value left;
    k3_value right;
    k3_value product;
    k3_error error;
    char formatted[64];
    size_t required = 0u;

    if (ivhs_kaskad_zig_abi_version() != 1u) return 1;
    if (ivhs_kaskad_checked_mul_add_u64(7u, 9u, 4u, &result) != 0u || result != 67u) return 2;
    if (k3_from_i64(12345, &left, &error) != K3_OK) return 3;
    if (k3_from_i64(6789, &right, &error) != K3_OK) return 4;
    if (k3_multiply(&left, &right, &product, &error) != K3_OK) return 5;
    if (k3_format(&product, formatted, sizeof formatted, &required, &error) != K3_OK) return 6;
    if (strcmp(formatted, "83810205") != 0) return 7;
    return 0;
}
