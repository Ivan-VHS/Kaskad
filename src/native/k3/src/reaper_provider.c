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


#include "reaper/provider_sdk_v1.h"
#include <string.h>

static ReaperTypedStatus kaskad_compare_handler(
    void *context, const ReaperTypedValue *arguments, size_t count, ReaperTypedValue *result
) {
    char left[512], right[512];
    (void)context;
    if (arguments == NULL || result == NULL || count != 2U ||
        arguments[0].kind != REAPER_TYPED_UTF8 || arguments[1].kind != REAPER_TYPED_UTF8 ||
        arguments[0].as.text.data == NULL || arguments[1].as.text.data == NULL ||
        arguments[0].as.text.length == 0U || arguments[1].as.text.length == 0U ||
        arguments[0].as.text.length >= sizeof(left) || arguments[1].as.text.length >= sizeof(right) ||
        memchr(arguments[0].as.text.data, '\0', arguments[0].as.text.length) != NULL ||
        memchr(arguments[1].as.text.data, '\0', arguments[1].as.text.length) != NULL)
        return REAPER_TYPED_INVALID_ARGUMENT;
    memcpy(left, arguments[0].as.text.data, arguments[0].as.text.length);
    left[arguments[0].as.text.length] = '\0';
    memcpy(right, arguments[1].as.text.data, arguments[1].as.text.length);
    right[arguments[1].as.text.length] = '\0';
    const int32_t ordering = kaskad_reaper_k3_compare_v1(left, right);
    if (ordering < -1 || ordering > 1) return REAPER_TYPED_HANDLER_ERROR;
    result->kind = REAPER_TYPED_I64;
    result->flags = 0U;
    result->as.i64 = ordering;
    return REAPER_TYPED_OK;
}

int32_t reaper_provider_register_v1(const ReaperProviderHostV1 *host) {
    static const ReaperTypedArgumentSpec args[] = {
        {.kind = REAPER_TYPED_UTF8, .max_length = 511U},
        {.kind = REAPER_TYPED_UTF8, .max_length = 511U}
    };
    static const ReaperTypedOperationSpec operation = {
        .domain = "k3", .name = "compare",
        .abi_major = 1U, .abi_minor = 0U, .required_capabilities = 0U,
        .arguments = args, .argument_count = 2U,
        .result = {.kind = REAPER_TYPED_I64},
        .handler = kaskad_compare_handler, .context = NULL
    };
    static const ReaperProviderExportV1 provider_export = {
        .struct_size = (uint32_t)sizeof(ReaperProviderExportV1),
        .contract_suffix = "k3.compare",
        .domain = "k3", .name = "compare",
        .abi_major = 1U, .abi_minor = 0U, .effects = 0U,
        .operation = &operation
    };
    if (host == NULL || host->struct_size < (uint32_t)sizeof(*host) ||
        host->abi_version != REAPER_PROVIDER_SDK_ABI_VERSION ||
        host->identity == NULL || host->register_export == NULL)
        return REAPER_PROVIDER_SDK_ABI_MISMATCH;
    return host->register_export(host->context, &provider_export);
}
