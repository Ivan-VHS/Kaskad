#ifndef KASKAD_REAPER_PROVIDER_H
#define KASKAD_REAPER_PROVIDER_H

#include <stdint.h>

#if defined(_WIN32)
#  if defined(KASKAD_REAPER_PROVIDER_BUILD)
#    define KASKAD_REAPER_PROVIDER_API __declspec(dllexport)
#  else
#    define KASKAD_REAPER_PROVIDER_API __declspec(dllimport)
#  endif
#else
#  define KASKAD_REAPER_PROVIDER_API __attribute__((visibility("default")))
#endif

#ifdef __cplusplus
extern "C" {
#endif

#define KASKAD_REAPER_PROVIDER_ABI_VERSION UINT32_C(1)

KASKAD_REAPER_PROVIDER_API uint32_t kaskad_reaper_provider_abi_compatible_v1(uint32_t requested_abi);
KASKAD_REAPER_PROVIDER_API int32_t kaskad_reaper_k3_word_valid_v1(const char* word);
KASKAD_REAPER_PROVIDER_API int32_t kaskad_reaper_k3_compare_v1(const char* left, const char* right);
KASKAD_REAPER_PROVIDER_API int64_t kaskad_reaper_k3_depth_v1(const char* word);

#ifdef __cplusplus
}
#endif

#endif
