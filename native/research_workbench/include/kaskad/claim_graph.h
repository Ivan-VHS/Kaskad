#ifndef KASKAD_CLAIM_GRAPH_H
#define KASKAD_CLAIM_GRAPH_H

#include <stddef.h>
#include <stdint.h>

#ifdef __cplusplus
extern "C" {
#endif

#define KG_MAX_NODES 512u
#define KG_MAX_EDGES 1024u
#define KG_ID_BYTES 64u
#define KG_KIND_BYTES 32u
#define KG_STATUS_BYTES 112u
#define KG_SOURCE_BYTES 256u
#define KG_REFERENCE_BYTES 256u
#define KG_SHA_BYTES 41u

typedef struct kg_claim_node {
    char id[KG_ID_BYTES];
    char kind[KG_KIND_BYTES];
    char evidence_status[KG_STATUS_BYTES];
    char source[KG_SOURCE_BYTES];
    char proof_reference[KG_REFERENCE_BYTES];
    uint32_t topological_rank;
    uint32_t dependency_count;
    uint32_t dependent_count;
} kg_claim_node;

typedef struct kg_claim_edge {
    uint16_t from_index;
    uint16_t to_index;
    char relation[48];
} kg_claim_edge;

typedef struct kg_claim_graph {
    char theory_version[24];
    char source_registry_blob_sha[KG_SHA_BYTES];
    size_t node_count;
    size_t edge_count;
    kg_claim_node nodes[KG_MAX_NODES];
    kg_claim_edge edges[KG_MAX_EDGES];
    int unique_node_ids;
    int every_edge_endpoint_exists;
    int acyclic;
    int topological_order_valid;
} kg_claim_graph;

typedef enum kg_result {
    KG_OK = 0,
    KG_INVALID_ARGUMENT,
    KG_JSON_INVALID,
    KG_SCHEMA_MISMATCH,
    KG_LIMIT_EXCEEDED,
    KG_DUPLICATE_NODE,
    KG_MISSING_ENDPOINT,
    KG_TOPOLOGY_INVALID
} kg_result;

const char *kg_result_name(kg_result result);
kg_result kg_claim_graph_parse(const char *json, size_t json_bytes,
                               kg_claim_graph *graph,
                               char *error_text, size_t error_capacity);
int kg_claim_graph_find_node(const kg_claim_graph *graph, const char *claim_id);
size_t kg_claim_graph_count_status(const kg_claim_graph *graph,
                                   const char *evidence_status);

#ifdef __cplusplus
}
#endif
#endif
