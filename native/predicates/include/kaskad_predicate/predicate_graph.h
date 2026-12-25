#ifndef KASKAD_PREDICATE_GRAPH_H
#define KASKAD_PREDICATE_GRAPH_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

typedef enum {
    KP_EDGE_DATA = 1,
    KP_EDGE_GUARD = 2,
    KP_EDGE_INVALIDATE = 3,
    KP_EDGE_MOD_RESIDUE = 4,
    KP_EDGE_FALLBACK = 5
} kp_edge_kind;

typedef enum {
    KP_OK = 0,
    KP_INVALID_ARGUMENT = 1,
    KP_BUDGET_EXCEEDED = 2,
    KP_INVALID_NODE = 3,
    KP_INVALID_EDGE = 4,
    KP_DUPLICATE = 5,
    KP_CYCLE_UNSUPPORTED = 6,
    KP_OUTPUT_TOO_SMALL = 7,
    KP_ARITHMETIC_ERROR = 8
} kp_status;

typedef struct {
    const char *uid;
    uint32_t step_budget;
} kp_node;

typedef struct {
    size_t source;
    size_t target;
    kp_edge_kind kind;
    uint64_t modulus;
    uint64_t residue;
} kp_edge;

typedef struct {
    const kp_node *nodes;
    size_t node_count;
    const kp_edge *edges;
    size_t edge_count;
} kp_graph;

typedef struct {
    size_t max_nodes;
    size_t max_edges;
    size_t max_in_degree;
    size_t max_out_degree;
} kp_limits;

typedef struct {
    size_t node_count;
    size_t edge_count;
    size_t ordered_count;
} kp_report;

/* C17 v1 accepts only DAGs. Cyclic SCC execution remains Python-reference-only. */
kp_status kp_validate_dag(
    const kp_graph *graph,
    const kp_limits *limits,
    size_t *ordered_nodes,
    size_t ordered_capacity,
    kp_report *report
);

/* Overflow-safe operations in Z/modulus Z. */
kp_status kp_mod_add(
    uint64_t modulus,
    uint64_t left,
    uint64_t right,
    uint64_t *result
);

kp_status kp_mod_multiply(
    uint64_t modulus,
    uint64_t left,
    uint64_t right,
    uint64_t *result
);

#ifdef __cplusplus
}
#endif

#endif
