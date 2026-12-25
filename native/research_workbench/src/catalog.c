#include "kaskad/workbench_catalog.h"

#include <string.h>

static const kw_source g_sources[] = {
    {
        "claim-dependency-graph",
        "K3 claim dependency graph",
        "docs/K3_CLAIM_DEPENDENCY_GRAPH.v1.json",
        "Graph / dependencies",
        "Read-only view of explicit claim-registry dependencies. Edges are not proof judgements.",
        KW_SOURCE_CLAIM_GRAPH
    },
    {
        "research-index",
        "Research index",
        "docs/INDEX.md",
        "Navigation",
        "A navigation index; linked primary records remain authoritative.",
        KW_SOURCE_FILE
    },
    {
        "k3-theory",
        "V'yunenko Theory",
        "docs/VYUNENKO_THEORY.md",
        "Mathematics",
        "Read the stated assumptions and claim status in the source record.",
        KW_SOURCE_FILE
    },
    {
        "k3-syntax",
        "K3 canonical syntax",
        "docs/K3_CANONICAL_SYNTAX.md",
        "Mathematics",
        "The canonical syntax specification is not a proof of derived claims.",
        KW_SOURCE_FILE
    },
    {
        "claim-registry",
        "K3 claim registry",
        "docs/K3_CLAIM_REGISTRY.json",
        "Research records",
        "Registry labels preserve claim-level status; they are not software test results.",
        KW_SOURCE_FILE
    },
    {
        "proof-framework",
        "Formal proof framework",
        "docs/FORMAL_EPISTEMIC_AND_PROOF_FRAMEWORK.md",
        "Proof obligations",
        "A proof record requires its own assumptions, dependencies and review status.",
        KW_SOURCE_FILE
    },
    {
        "development-status",
        "Development status",
        "docs/DEVELOPMENT_STATUS.md",
        "Engineering evidence",
        "Implementation and CI status do not establish unrestricted mathematical truth.",
        KW_SOURCE_FILE
    },
    {
        "native-function-catalog",
        "Native function catalog",
        NULL,
        "Developer tools",
        "Shows the existing C registry and marks only connected C actions as runnable.",
        KW_SOURCE_FUNCTION_CATALOG
    }
};

const kw_source *kw_catalog_sources(size_t *count)
{
    if (count != NULL) *count = sizeof(g_sources) / sizeof(g_sources[0]);
    return g_sources;
}

const kw_source *kw_catalog_find(const char *id)
{
    size_t index;
    const size_t count = sizeof(g_sources) / sizeof(g_sources[0]);
    if (id == NULL || id[0] == '\0') return NULL;
    for (index = 0u; index < count; ++index) {
        if (strcmp(g_sources[index].id, id) == 0) return &g_sources[index];
    }
    return NULL;
}

static int valid_relative_path(const char *path)
{
    const char *cursor;
    if (path == NULL || path[0] == '\0' || path[0] == '/' || path[0] == '\\') return 0;
    cursor = path;
    while (*cursor != '\0') {
        const char *segment = cursor;
        while (*cursor != '\0' && *cursor != '/' && *cursor != '\\') ++cursor;
        if ((size_t)(cursor - segment) == 2u && segment[0] == '.' && segment[1] == '.') return 0;
        if (*cursor != '\0') ++cursor;
    }
    return 1;
}

int kw_catalog_validate(void)
{
    size_t left, right;
    const size_t count = sizeof(g_sources) / sizeof(g_sources[0]);
    if (count == 0u) return 0;
    for (left = 0u; left < count; ++left) {
        const kw_source *item = &g_sources[left];
        if (item->id == NULL || item->id[0] == '\0' ||
            item->title == NULL || item->title[0] == '\0' ||
            item->area == NULL || item->area[0] == '\0' ||
            item->boundary == NULL || item->boundary[0] == '\0') return 0;
        if (item->kind == KW_SOURCE_FILE || item->kind == KW_SOURCE_CLAIM_GRAPH) {
            if (!valid_relative_path(item->path)) return 0;
            if (item->kind == KW_SOURCE_CLAIM_GRAPH &&
                strcmp(item->path, "docs/K3_CLAIM_DEPENDENCY_GRAPH.v1.json") != 0) return 0;
        } else if (item->kind == KW_SOURCE_FUNCTION_CATALOG) {
            if (item->path != NULL) return 0;
        } else return 0;
        for (right = left + 1u; right < count; ++right) {
            if (strcmp(item->id, g_sources[right].id) == 0) return 0;
        }
    }
    return 1;
}
