#include "kaskad/reaper_provider.h"

#include <assert.h>
#include <stdint.h>

int main(void) {
    assert(kaskad_reaper_provider_abi_compatible_v1(1U) == 1U);
    assert(kaskad_reaper_provider_abi_compatible_v1(2U) == 0U);
    assert(kaskad_reaper_k3_word_valid_v1("123k") == 1);
    assert(kaskad_reaper_k3_word_valid_v1("-12k") == 1);
    assert(kaskad_reaper_k3_word_valid_v1("01k") == 0);
    assert(kaskad_reaper_k3_word_valid_v1(NULL) == -1);
    assert(kaskad_reaper_k3_compare_v1("2", "10") < 0);
    assert(kaskad_reaper_k3_compare_v1("10", "2") > 0);
    assert(kaskad_reaper_k3_compare_v1("10", "10") == 0);
    assert(kaskad_reaper_k3_compare_v1("bad", "10") == -3);
    assert(kaskad_reaper_k3_depth_v1("123k") == 1);
    assert(kaskad_reaper_k3_depth_v1(NULL) == -1);
    return 0;
}
