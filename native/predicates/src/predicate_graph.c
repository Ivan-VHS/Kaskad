#include "kaskad_predicate/predicate_graph.h"

#include <stdlib.h>
#include <string.h>

static int kp_valid_kind(kp_edge_kind kind)
{
    return kind >= KP_EDGE_DATA && kind <= KP_EDGE_FALLBACK;
}

static int kp_id_compare(const kp_graph *graph, size_t left, size_t right)
{
    return strcmp(graph->nodes[left].uid, graph->nodes[right].uid);
}

kp_status kp_validate_dag(
    const kp_graph *graph,
    const kp_limits *limits,
    size_t *ordered_nodes,
    size_t ordered_capacity,
    kp_report *report
)
{
    size_t *indegree = NULL;
    size_t *outdegree = NULL;
    unsigned char *selected = NULL;
    size_t index;
    size_t other;
    size_t ordered = 0U;
    kp_status status = KP_OK;

    if (graph == NULL || limits == NULL || report == NULL ||
        graph->nodes == NULL || graph->node_count == 0U ||
        (graph->edge_count > 0U && graph->edges == NULL) ||
        limits->max_nodes == 0U || limits->max_edges == 0U ||
        limits->max_in_degree == 0U || limits->max_out_degree == 0U) {
        return KP_INVALID_ARGUMENT;
    }
    report->node_count = graph->node_count;
    report->edge_count = graph->edge_count;
    report->ordered_count = 0U;

    if (graph->node_count > limits->max_nodes ||
        graph->edge_count > limits->max_edges) {
        return KP_BUDGET_EXCEEDED;
    }
    if (ordered_nodes == NULL || ordered_capacity < graph->node_count) {
        return KP_OUTPUT_TOO_SMALL;
    }

    indegree = (size_t *)calloc(graph->node_count, sizeof(*indegree));
    outdegree = (size_t *)calloc(graph->node_count, sizeof(*outdegree));
    selected = (unsigned char *)calloc(graph->node_count, sizeof(*selected));
    if (indegree == NULL || outdegree == NULL || selected == NULL) {
        status = KP_INVALID_ARGUMENT;
        goto cleanup;
    }

    for (index = 0U; index < graph->node_count; ++index) {
        if (graph->nodes[index].uid == NULL || graph->nodes[index].uid[0] == '\0') {
            status = KP_INVALID_NODE;
            goto cleanup;
        }
        for (other = index + 1U; other < graph->node_count; ++other) {
            if (graph->nodes[other].uid == NULL) {
                status = KP_INVALID_NODE;
                goto cleanup;
            }
            if (strcmp(graph->nodes[index].uid, graph->nodes[other].uid) == 0) {
                status = KP_DUPLICATE;
                goto cleanup;
            }
        }
    }

    for (index = 0U; index < graph->edge_count; ++index) {
        const kp_edge *edge = &graph->edges[index];
        if (edge->source >= graph->node_count || edge->target >= graph->node_count ||
            !kp_valid_kind(edge->kind) || edge->source == edge->target) {
            status = KP_INVALID_EDGE;
            goto cleanup;
        }
        if (edge->kind == KP_EDGE_MOD_RESIDUE &&
            (edge->modulus < 2U || edge->residue >= edge->modulus)) {
            status = KP_INVALID_EDGE;
            goto cleanup;
        }
        for (other = index + 1U; other < graph->edge_count; ++other) {
            const kp_edge *candidate = &graph->edges[other];
            if (edge->source == candidate->source &&
                edge->target == candidate->target &&
                edge->kind == candidate->kind) {
                status = KP_DUPLICATE;
                goto cleanup;
            }
        }
        ++indegree[edge->target];
        ++outdegree[edge->source];
    }

    for (index = 0U; index < graph->node_count; ++index) {
        if (indegree[index] > limits->max_in_degree ||
            outdegree[index] > limits->max_out_degree) {
            status = KP_BUDGET_EXCEEDED;
            goto cleanup;
        }
    }

    while (ordered < graph->node_count) {
        size_t choice = graph->node_count;
        for (index = 0U; index < graph->node_count; ++index) {
            if (selected[index] == 0U && indegree[index] == 0U &&
                (choice == graph->node_count ||
                 kp_id_compare(graph, index, choice) < 0)) {
                choice = index;
            }
        }
        if (choice == graph->node_count) {
            status = KP_CYCLE_UNSUPPORTED;
            goto cleanup;
        }
        selected[choice] = 1U;
        ordered_nodes[ordered++] = choice;
        for (index = 0U; index < graph->edge_count; ++index) {
            const kp_edge *edge = &graph->edges[index];
            if (edge->source == choice && selected[edge->target] == 0U) {
                --indegree[edge->target];
            }
        }
    }
    report->ordered_count = ordered;

cleanup:
    free(indegree);
    free(outdegree);
    free(selected);
    return status;
}

kp_status kp_mod_add(
    uint64_t modulus,
    uint64_t left,
    uint64_t right,
    uint64_t *result
)
{
    uint64_t a;
    uint64_t b;
    if (modulus < 2U || result == NULL) {
        return KP_ARITHMETIC_ERROR;
    }
    a = left % modulus;
    b = right % modulus;
    *result = (a >= modulus - b) ? (a - (modulus - b)) : (a + b);
    return KP_OK;
}

kp_status kp_mod_multiply(
    uint64_t modulus,
    uint64_t left,
    uint64_t right,
    uint64_t *result
)
{
    uint64_t a;
    uint64_t b;
    uint64_t accumulator = 0U;
    if (modulus < 2U || result == NULL) {
        return KP_ARITHMETIC_ERROR;
    }
    a = left % modulus;
    b = right % modulus;
    while (b != 0U) {
        if ((b & UINT64_C(1)) != 0U) {
            const uint64_t complement = modulus - a;
            accumulator = (accumulator >= complement)
                ? (accumulator - complement)
                : (accumulator + a);
        }
        b >>= 1U;
        if (b != 0U) {
            const uint64_t complement = modulus - a;
            a = (a >= complement) ? (a - complement) : (a + a);
        }
    }
    *result = accumulator;
    return KP_OK;
}
