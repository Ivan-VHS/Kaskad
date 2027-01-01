#include "kaskad/k3.h"
#include "kaskad/reaper_provider.h"

#include <stdint.h>

uint32_t kaskad_reaper_provider_abi_compatible_v1(uint32_t requested_abi) {
    return requested_abi == KASKAD_REAPER_PROVIDER_ABI_VERSION ? UINT32_C(1) : UINT32_C(0);
}

int32_t kaskad_reaper_k3_word_valid_v1(const char* word) {
    k3_value value;
    k3_error error;
    if (word == NULL) return -1;
    return k3_parse(word, &value, &error) == K3_OK && k3_value_is_valid(&value) ? 1 : 0;
}

int32_t kaskad_reaper_k3_compare_v1(const char* left, const char* right) {
    k3_value left_value;
    k3_value right_value;
    k3_error error;
    int ordering = 0;
    if (left == NULL || right == NULL) return -2;
    if (k3_parse(left, &left_value, &error) != K3_OK) return -3;
    if (k3_parse(right, &right_value, &error) != K3_OK) return -4;
    if (k3_compare(&left_value, &right_value, &ordering, &error) != K3_OK) return -5;
    return (int32_t)ordering;
}

int64_t kaskad_reaper_k3_depth_v1(const char* word) {
    k3_value value;
    k3_error error;
    size_t depth = 0U;
    if (word == NULL || k3_parse(word, &value, &error) != K3_OK) return -1;
    if (k3_depth(&value, &depth, &error) != K3_OK || depth > (size_t)INT64_MAX) return -1;
    return (int64_t)depth;
}
