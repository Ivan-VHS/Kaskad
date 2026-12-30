#ifndef KASKAD_STUDIO_K3_WORKSPACE_H
#define KASKAD_STUDIO_K3_WORKSPACE_H

#include <stddef.h>
#include "kaskad/k3.h"

#ifdef __cplusplus
extern "C" {
#endif

typedef enum {
    K3_STUDIO_ADD = 0,
    K3_STUDIO_SUBTRACT,
    K3_STUDIO_MULTIPLY,
    K3_STUDIO_COMPARE
} k3_studio_operation;

/* Exact finite K3 computation. This API does not establish mathematical proof. */
k3_status kaskad_studio_k3_calculate(
    const char *left_word,
    const char *right_word,
    k3_studio_operation operation,
    char *output,
    size_t capacity,
    k3_error *error
);

#ifdef __cplusplus
}
#endif

#endif
