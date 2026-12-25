#ifndef KASKAD_CLAIM_GRAPH_VIEW_H
#define KASKAD_CLAIM_GRAPH_VIEW_H
#ifdef _WIN32
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#ifdef __cplusplus
extern "C" {
#endif
BOOL kg_graph_view_open(HWND owner, const wchar_t *graph_path);
#ifdef __cplusplus
}
#endif
#endif
#endif
