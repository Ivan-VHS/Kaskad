#ifndef KASKAD_STUDIO_PEER_BRIDGE_H
#define KASKAD_STUDIO_PEER_BRIDGE_H

#include <stddef.h>
#include <wchar.h>

#ifdef __cplusplus
extern "C" {
#endif

#define KS_PEER_EXECUTABLE_CAP 1024u
#define KS_PEER_OUTPUT_CAP (256u * 1024u)
#define KS_PEER_ERROR_CAP 512u

typedef enum ks_peer_operation {
    KS_PEER_REAPER_VERSION = 0,
    KS_PEER_REAPER_CAPABILITIES,
    KS_PEER_REAPER_TOKENS,
    KS_PEER_REAPER_EVAL_I64,
    KS_PEER_PYTYLIKI_PROFILE,
    KS_PEER_PYTYLIKI_SUITE,
    KS_PEER_K3_PARSE,
    KS_PEER_K3_FORMAT,
    KS_PEER_K3_ADD,
    KS_PEER_K3_SUBTRACT,
    KS_PEER_K3_MULTIPLY
} ks_peer_operation;

typedef struct ks_peer_settings {
    wchar_t reaper_cli[KS_PEER_EXECUTABLE_CAP];
    wchar_t pytyliki_workbench_cli[KS_PEER_EXECUTABLE_CAP];
    wchar_t pytyliki_k3_cli[KS_PEER_EXECUTABLE_CAP];
    wchar_t settings_path[KS_PEER_EXECUTABLE_CAP * 2u];
} ks_peer_settings;

int ks_peer_settings_load(ks_peer_settings *settings);
int ks_peer_settings_save(const ks_peer_settings *settings);
int ks_peer_path_is_executable(const wchar_t *path);
int ks_peer_execute(const ks_peer_settings *settings,
                    ks_peer_operation operation,
                    const wchar_t *argument_one,
                    const wchar_t *argument_two,
                    char *output,
                    size_t output_capacity,
                    int *exit_code,
                    wchar_t *error_text,
                    size_t error_capacity);

#ifdef __cplusplus
}
#endif

#endif
