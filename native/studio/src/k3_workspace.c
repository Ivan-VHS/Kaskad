#include "kaskad_studio/k3_workspace.h"

#include <stdio.h>
#include <string.h>

static k3_status workspace_error(k3_error *error, k3_status code, const char *message)
{
    if (error != NULL) {
        error->code = code;
        (void)snprintf(error->message, sizeof error->message, "%s",
                       message != NULL ? message : "");
    }
    return code;
}

k3_status kaskad_studio_k3_calculate(
    const char *left_word,
    const char *right_word,
    k3_studio_operation operation,
    char *output,
    size_t capacity,
    k3_error *error)
{
    k3_value left;
    k3_value right;
    k3_value result;
    k3_status status;
    size_t required = 0U;

    if (output != NULL && capacity > 0U) output[0] = '\0';
    if (left_word == NULL || right_word == NULL || output == NULL || capacity == 0U) {
        return workspace_error(error, K3_INVALID_ARGUMENT,
                                "left, right, output and nonzero capacity are required");
    }

    status = k3_parse(left_word, &left, error);
    if (status != K3_OK) return status;

    status = k3_parse(right_word, &right, error);
    if (status != K3_OK) return status;

    switch (operation) {
        case K3_STUDIO_ADD:
            status = k3_add(&left, &right, &result, error);
            break;
        case K3_STUDIO_SUBTRACT:
            status = k3_subtract(&left, &right, &result, error);
            break;
        case K3_STUDIO_MULTIPLY:
            status = k3_multiply(&left, &right, &result, error);
            break;
        case K3_STUDIO_COMPARE: {
            int ordering = 0;
            const char *comparison;

            status = k3_compare(&left, &right, &ordering, error);
            if (status != K3_OK) return status;

            comparison = ordering < 0 ? "LESS" :
                         ordering > 0 ? "GREATER" : "EQUAL";
            required = strlen(comparison) + 1U;
            if (capacity < required) {
                return workspace_error(error, K3_BUFFER_TOO_SMALL,
                                        "comparison output buffer is too small");
            }
            (void)memcpy(output, comparison, required);
            return K3_OK;
        }
        default:
            return workspace_error(error, K3_INVALID_ARGUMENT,
                                    "unsupported K3 workspace operation");
    }

    if (status != K3_OK) return status;
    return k3_format(&result, output, capacity, &required, error);
}
