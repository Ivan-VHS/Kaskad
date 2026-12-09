#include "kaskad/studio_catalog.h"

#include <string.h>

static const ks_section g_sections[] = {
    { KS_SECTION_HOME, "HOME", "", "Research overview, local repository state and connected tools" },
    { KS_SECTION_PROJECT, "PROJECT", "", "Repository files, source editing, navigation and search" },
    { KS_SECTION_FOUNDATIONS, "FOUNDATIONS", "docs/01-foundations", "Definitions, terminology and mathematical assumptions" },
    { KS_SECTION_THEORY, "K3 THEORY", "docs/02-core-theory", "Canonical K3 theory and mathematical architecture" },
    { KS_SECTION_PROOFS, "PROOFS", "docs/03-proofs-and-theorems", "Proof texts, dependencies and review records" },
    { KS_SECTION_OPEN_PROBLEMS, "OPEN PROBLEMS", "docs/06-open-problems", "Hypotheses, unresolved claims and proof obligations" },
    { KS_SECTION_COUNTEREXAMPLES, "COUNTEREXAMPLES", "docs/K3_COUNTEREXAMPLES_AND_BOUNDARIES.md", "Known witnesses, limitations and rejected overgeneralizations" },
    { KS_SECTION_EVIDENCE, "EVIDENCE", "docs/08-computational-evidence", "Finite checks, reproducibility and implementation traces" },
    { KS_SECTION_RESEARCH, "RESEARCH TRACKS", "research", "Independent research programmes and their own claim registers" },
    { KS_SECTION_SCHEMAS, "SCHEMAS", "schemas", "Versioned JSON and JSON Schema contracts" },
    { KS_SECTION_TESTS, "TESTS & VECTORS", "tests", "Reference vectors, regression tests and fixtures" },
    { KS_SECTION_NATIVE, "NATIVE TOOLS", "native", "C11 search, function registry and native Studio implementation" },
    { KS_SECTION_INTEGRATIONS, "INTEGRATIONS", "integrations", "Repository integrations and explicit adapter contracts" },
    { KS_SECTION_WORKFLOWS, "CI / WORKFLOWS", ".github/workflows", "Repository verification and release workflow definitions" },
    { KS_SECTION_PEERS, "PEER REPOSITORIES", "", "Reaper and Pytyliki native services connected through explicit local executables" }
};

const ks_section *ks_studio_sections(size_t *count)
{
    if (count != NULL) {
        *count = sizeof(g_sections) / sizeof(g_sections[0]);
    }
    return g_sections;
}

const ks_section *ks_studio_section_find(ks_section_id id)
{
    size_t index;
    const size_t count = sizeof(g_sections) / sizeof(g_sections[0]);
    for (index = 0u; index < count; ++index) {
        if (g_sections[index].id == id) {
            return &g_sections[index];
        }
    }
    return NULL;
}

int ks_studio_relative_path_valid(const char *path)
{
    const char *cursor;
    if (path == NULL) {
        return 0;
    }
    if (path[0] == '\0') {
        return 1;
    }
    if (path[0] == '/' || path[0] == '\\') {
        return 0;
    }
    if (path[0] != '\0' && path[1] == ':') {
        return 0;
    }
    cursor = path;
    while (*cursor != '\0') {
        const char *segment = cursor;
        while (*cursor != '\0' && *cursor != '/' && *cursor != '\\') {
            ++cursor;
        }
        if ((size_t)(cursor - segment) == 2u &&
            segment[0] == '.' && segment[1] == '.') {
            return 0;
        }
        if (*cursor != '\0') {
            ++cursor;
        }
    }
    return 1;
}

int ks_studio_is_source_extension(const char *path)
{
    const char *base;
    const char *dot;
    static const char *const extensions[] = {
        ".md", ".markdown", ".rpr", ".json", ".schema", ".txt",
        ".c", ".h", ".hpp", ".yml", ".yaml", ".toml", ".ini",
        ".cmake", ".py", ".mjs", ".js", ".sh", ".ps1", ".csv",
        ".xml", ".svg", ".html", ".css", ".bat"
    };
    size_t index;

    if (path == NULL || path[0] == '\0') {
        return 0;
    }
    base = strrchr(path, '/');
    if (base == NULL) {
        base = strrchr(path, '\\');
    }
    base = base != NULL ? base + 1 : path;
    dot = strrchr(base, '.');
    if (dot == NULL) {
        return strcmp(base, "CMakeLists.txt") == 0 ||
               strcmp(base, "Makefile") == 0 ||
               strcmp(base, "LICENSE") == 0;
    }
    for (index = 0u; index < sizeof(extensions) / sizeof(extensions[0]); ++index) {
        if (_stricmp != NULL) {
            /* The portable comparison below is sufficient for ASCII suffixes. */
        }
        {
            const char *left = dot;
            const char *right = extensions[index];
            while (*left != '\0' && *right != '\0') {
                char a = *left++;
                char b = *right++;
                if (a >= 'A' && a <= 'Z') a = (char)(a - 'A' + 'a');
                if (b >= 'A' && b <= 'Z') b = (char)(b - 'A' + 'a');
                if (a != b) break;
            }
            if (*left == '\0' && *right == '\0') return 1;
        }
    }
    return 0;
}

int ks_studio_catalog_validate(void)
{
    size_t left;
    size_t right;
    const size_t count = sizeof(g_sections) / sizeof(g_sections[0]);
    if (count != (size_t)KS_SECTION_COUNT) return 0;
    for (left = 0u; left < count; ++left) {
        const ks_section *section = &g_sections[left];
        if (section->id < KS_SECTION_HOME || section->id >= KS_SECTION_COUNT ||
            section->label == NULL || section->label[0] == '\0' ||
            section->relative_path == NULL ||
            section->description == NULL || section->description[0] == '\0' ||
            !ks_studio_relative_path_valid(section->relative_path)) {
            return 0;
        }
        for (right = left + 1u; right < count; ++right) {
            if (section->id == g_sections[right].id ||
                strcmp(section->label, g_sections[right].label) == 0) {
                return 0;
            }
        }
    }
    return 1;
}
