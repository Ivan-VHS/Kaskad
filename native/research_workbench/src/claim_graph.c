#include "kaskad/claim_graph.h"

#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define KG_MAX_JSON_BYTES (1024u * 1024u)
#define KG_MAX_TOKENS 16384u
#define KG_MAX_DEPTH 40u

typedef enum token_type { JT_OBJECT, JT_ARRAY, JT_STRING, JT_PRIMITIVE } token_type;
typedef struct token {
    token_type type;
    size_t start, end, next;
} token;
typedef struct parser {
    const char *text;
    size_t length, cursor, count, depth;
    token *tokens;
} parser;

static void set_error(char *out, size_t cap, const char *message)
{
    if (out != NULL && cap != 0u) (void)snprintf(out, cap, "%s", message != NULL ? message : "");
}

static void skip_space(parser *p)
{
    while (p->cursor < p->length) {
        char c = p->text[p->cursor];
        if (c != ' ' && c != '\t' && c != '\r' && c != '\n') break;
        ++p->cursor;
    }
}

static size_t add_token(parser *p, token_type type, size_t start)
{
    size_t index;
    if (p->count >= KG_MAX_TOKENS) return SIZE_MAX;
    index = p->count++;
    p->tokens[index].type = type;
    p->tokens[index].start = start;
    p->tokens[index].end = start;
    p->tokens[index].next = index + 1u;
    return index;
}

static int parse_value(parser *p, size_t *out);

static int parse_string(parser *p, size_t *out)
{
    size_t index, start;
    if (p->cursor >= p->length || p->text[p->cursor] != '"') return 0;
    start = ++p->cursor;
    index = add_token(p, JT_STRING, start);
    if (index == SIZE_MAX) return 0;
    while (p->cursor < p->length) {
        unsigned char c = (unsigned char)p->text[p->cursor];
        if (c == '"') {
            p->tokens[index].end = p->cursor++;
            p->tokens[index].next = p->count;
            *out = index;
            return 1;
        }
        if (c < 0x20u) return 0;
        if (c == '\\') {
            size_t n;
            ++p->cursor;
            if (p->cursor >= p->length) return 0;
            c = (unsigned char)p->text[p->cursor++];
            if (c == 'u') {
                for (n = 0u; n < 4u; ++n) {
                    char h;
                    if (p->cursor >= p->length) return 0;
                    h = p->text[p->cursor++];
                    if (!((h >= '0' && h <= '9') || (h >= 'a' && h <= 'f') ||
                          (h >= 'A' && h <= 'F'))) return 0;
                }
            } else if (c != '"' && c != '\\' && c != '/' && c != 'b' &&
                       c != 'f' && c != 'n' && c != 'r' && c != 't') return 0;
        } else ++p->cursor;
    }
    return 0;
}

static int parse_container(parser *p, token_type type, size_t *out)
{
    char close = type == JT_OBJECT ? '}' : ']';
    size_t index;
    if (p->depth >= KG_MAX_DEPTH) return 0;
    index = add_token(p, type, p->cursor);
    if (index == SIZE_MAX) return 0;
    ++p->cursor;
    ++p->depth;
    skip_space(p);
    if (p->cursor < p->length && p->text[p->cursor] == close) {
        p->tokens[index].end = ++p->cursor;
        --p->depth;
        p->tokens[index].next = p->count;
        *out = index;
        return 1;
    }
    for (;;) {
        size_t child;
        if (type == JT_OBJECT) {
            size_t key;
            if (!parse_string(p, &key)) return 0;
            skip_space(p);
            if (p->cursor >= p->length || p->text[p->cursor++] != ':') return 0;
            skip_space(p);
        }
        if (!parse_value(p, &child)) return 0;
        skip_space(p);
        if (p->cursor >= p->length) return 0;
        if (p->text[p->cursor] == close) {
            p->tokens[index].end = ++p->cursor;
            --p->depth;
            p->tokens[index].next = p->count;
            *out = index;
            return 1;
        }
        if (p->text[p->cursor++] != ',') return 0;
        skip_space(p);
    }
}

static int parse_value(parser *p, size_t *out)
{
    size_t index, start;
    skip_space(p);
    if (p->cursor >= p->length) return 0;
    if (p->text[p->cursor] == '"') return parse_string(p, out);
    if (p->text[p->cursor] == '{') return parse_container(p, JT_OBJECT, out);
    if (p->text[p->cursor] == '[') return parse_container(p, JT_ARRAY, out);
    start = p->cursor;
    while (p->cursor < p->length) {
        char c = p->text[p->cursor];
        if (c == ',' || c == '}' || c == ']' || c == ' ' || c == '\t' || c == '\r' || c == '\n') break;
        ++p->cursor;
    }
    if (p->cursor == start) return 0;
    index = add_token(p, JT_PRIMITIVE, start);
    if (index == SIZE_MAX) return 0;
    p->tokens[index].end = p->cursor;
    p->tokens[index].next = p->count;
    *out = index;
    return 1;
}

static int token_is(const parser *p, size_t index, const char *value)
{
    size_t n = strlen(value);
    const token *t;
    if (index >= p->count) return 0;
    t = &p->tokens[index];
    return t->type == JT_STRING && t->end - t->start == n &&
        memcmp(p->text + t->start, value, n) == 0;
}

static int object_member(const parser *p, size_t object, const char *key, size_t *value)
{
    size_t cursor;
    if (object >= p->count || p->tokens[object].type != JT_OBJECT || value == NULL) return 0;
    cursor = object + 1u;
    while (cursor < p->tokens[object].next) {
        size_t candidate = cursor + 1u;
        if (candidate >= p->tokens[object].next) return 0;
        if (token_is(p, cursor, key)) { *value = candidate; return 1; }
        cursor = p->tokens[candidate].next;
    }
    return 0;
}

static size_t array_length(const parser *p, size_t array)
{
    size_t cursor, count = 0u;
    if (array >= p->count || p->tokens[array].type != JT_ARRAY) return 0u;
    cursor = array + 1u;
    while (cursor < p->tokens[array].next) { ++count; cursor = p->tokens[cursor].next; }
    return count;
}

static int array_item(const parser *p, size_t array, size_t wanted, size_t *out)
{
    size_t cursor, index = 0u;
    if (array >= p->count || p->tokens[array].type != JT_ARRAY || out == NULL) return 0;
    cursor = array + 1u;
    while (cursor < p->tokens[array].next) {
        if (index == wanted) { *out = cursor; return 1; }
        cursor = p->tokens[cursor].next;
        ++index;
    }
    return 0;
}

static int append_utf8(char *out, size_t cap, size_t *used, uint32_t cp)
{
    unsigned char b[4];
    size_t n;
    if (cp <= 0x7fu) { b[0]=(unsigned char)cp; n=1u; }
    else if (cp <= 0x7ffu) {
        b[0]=(unsigned char)(0xc0u|(cp>>6u)); b[1]=(unsigned char)(0x80u|(cp&0x3fu)); n=2u;
    } else if (cp <= 0xffffu) {
        b[0]=(unsigned char)(0xe0u|(cp>>12u)); b[1]=(unsigned char)(0x80u|((cp>>6u)&0x3fu));
        b[2]=(unsigned char)(0x80u|(cp&0x3fu)); n=3u;
    } else if (cp <= 0x10ffffu) {
        b[0]=(unsigned char)(0xf0u|(cp>>18u)); b[1]=(unsigned char)(0x80u|((cp>>12u)&0x3fu));
        b[2]=(unsigned char)(0x80u|((cp>>6u)&0x3fu)); b[3]=(unsigned char)(0x80u|(cp&0x3fu)); n=4u;
    } else return 0;
    if (*used + n >= cap) return 0;
    memcpy(out + *used, b, n); *used += n;
    return 1;
}

static int hex_value(char c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    if (c >= 'A' && c <= 'F') return c - 'A' + 10;
    return -1;
}

static int copy_string(const parser *p, size_t index, char *out, size_t cap)
{
    size_t cursor, used = 0u;
    const token *t;
    if (index >= p->count || out == NULL || cap == 0u || p->tokens[index].type != JT_STRING) return 0;
    t = &p->tokens[index];
    cursor = t->start;
    while (cursor < t->end) {
        unsigned char c = (unsigned char)p->text[cursor++];
        if (c == '\\') {
            char escaped = p->text[cursor++];
            if (escaped == 'u') {
                uint32_t cp = 0u;
                size_t i;
                for (i = 0u; i < 4u; ++i) {
                    int digit = hex_value(p->text[cursor++]);
                    if (digit < 0) return 0;
                    cp = (cp << 4u) | (uint32_t)digit;
                }
                if (!append_utf8(out, cap, &used, cp)) return 0;
                continue;
            }
            switch (escaped) {
            case '"': c='"'; break; case '\\': c='\\'; break; case '/': c='/'; break;
            case 'b': c='\b'; break; case 'f': c='\f'; break; case 'n': c='\n'; break;
            case 'r': c='\r'; break; case 't': c='\t'; break; default: return 0;
            }
        }
        if (used + 1u >= cap) return 0;
        out[used++] = (char)c;
    }
    out[used] = '\0';
    return 1;
}

static int get_string(const parser *p, size_t object, const char *key, char *out, size_t cap)
{
    size_t value;
    return object_member(p, object, key, &value) && copy_string(p, value, out, cap) && out[0] != '\0';
}

static int get_bool(const parser *p, size_t object, const char *key, int *out)
{
    size_t value;
    if (!object_member(p, object, key, &value) || value >= p->count ||
        p->tokens[value].type != JT_PRIMITIVE) return 0;
    if (p->tokens[value].end - p->tokens[value].start == 4u &&
        memcmp(p->text + p->tokens[value].start, "true", 4u) == 0) { *out=1; return 1; }
    if (p->tokens[value].end - p->tokens[value].start == 5u &&
        memcmp(p->text + p->tokens[value].start, "false", 5u) == 0) { *out=0; return 1; }
    return 0;
}

static int get_size(const parser *p, size_t object, const char *key, size_t *out)
{
    size_t value, cursor, result = 0u;
    if (!object_member(p, object, key, &value) || value >= p->count ||
        p->tokens[value].type != JT_PRIMITIVE || p->tokens[value].start == p->tokens[value].end) return 0;
    for (cursor = p->tokens[value].start; cursor < p->tokens[value].end; ++cursor) {
        char c = p->text[cursor];
        if (c < '0' || c > '9') return 0;
        if (result > (SIZE_MAX - (size_t)(c-'0')) / 10u) return 0;
        result = result * 10u + (size_t)(c-'0');
    }
    *out = result;
    return 1;
}

static int find_index(const kg_claim_graph *graph, const char *id)
{
    size_t i;
    for (i=0u; i<graph->node_count; ++i) if (strcmp(graph->nodes[i].id,id)==0) return (int)i;
    return -1;
}

const char *kg_result_name(kg_result result)
{
    switch (result) {
    case KG_OK: return "ok";
    case KG_INVALID_ARGUMENT: return "invalid-argument";
    case KG_JSON_INVALID: return "json-invalid";
    case KG_SCHEMA_MISMATCH: return "schema-mismatch";
    case KG_LIMIT_EXCEEDED: return "limit-exceeded";
    case KG_DUPLICATE_NODE: return "duplicate-node";
    case KG_MISSING_ENDPOINT: return "missing-endpoint";
    case KG_TOPOLOGY_INVALID: return "topology-invalid";
    default: return "unknown-result";
    }
}

kg_result kg_claim_graph_parse(const char *json, size_t json_bytes,
                               kg_claim_graph *graph, char *error_text, size_t error_capacity)
{
    parser p;
    size_t root, nodes_token, edges_token, order_token, validation_token;
    size_t declared_nodes, declared_edges, i;
    kg_result result = KG_JSON_INVALID;
    if (json == NULL || graph == NULL || json_bytes == 0u) return KG_INVALID_ARGUMENT;
    if (json_bytes > KG_MAX_JSON_BYTES) return KG_LIMIT_EXCEEDED;
    memset(graph, 0, sizeof(*graph));
    memset(&p, 0, sizeof(p));
    p.text=json; p.length=json_bytes;
    p.tokens=(token *)calloc(KG_MAX_TOKENS, sizeof(token));
    if (p.tokens == NULL) return KG_LIMIT_EXCEEDED;
    if (!parse_value(&p,&root)) goto done;
    skip_space(&p);
    if (p.cursor != p.length || root != 0u || p.tokens[root].type != JT_OBJECT) goto done;
    {
        char schema[16], graph_id[64], registry_path[96];
        if (!get_string(&p,root,"schema_version",schema,sizeof(schema)) ||
            !get_string(&p,root,"graph_id",graph_id,sizeof(graph_id)) ||
            !get_string(&p,root,"source_registry_path",registry_path,sizeof(registry_path)) ||
            strcmp(schema,"1.0.0")!=0 ||
            strcmp(graph_id,"KASKAD-K3-CLAIM-DEPENDENCY-GRAPH")!=0 ||
            strcmp(registry_path,"docs/K3_CLAIM_REGISTRY.json")!=0 ||
            !get_string(&p,root,"theory_version",graph->theory_version,sizeof(graph->theory_version)) ||
            !get_string(&p,root,"source_registry_blob_sha",graph->source_registry_blob_sha,sizeof(graph->source_registry_blob_sha)) ||
            !get_size(&p,root,"node_count",&declared_nodes) ||
            !get_size(&p,root,"edge_count",&declared_edges)) {
            result=KG_SCHEMA_MISMATCH; set_error(error_text,error_capacity,"Unsupported graph schema or missing metadata."); goto done;
        }
    }
    if (!object_member(&p,root,"nodes",&nodes_token) ||
        !object_member(&p,root,"edges",&edges_token) ||
        !object_member(&p,root,"topological_order",&order_token) ||
        !object_member(&p,root,"validation",&validation_token) ||
        p.tokens[nodes_token].type!=JT_ARRAY || p.tokens[edges_token].type!=JT_ARRAY ||
        p.tokens[order_token].type!=JT_ARRAY || p.tokens[validation_token].type!=JT_OBJECT) {
        result=KG_SCHEMA_MISMATCH; set_error(error_text,error_capacity,"Graph arrays or validation object are missing."); goto done;
    }
    graph->node_count=array_length(&p,nodes_token);
    graph->edge_count=array_length(&p,edges_token);
    if (graph->node_count==0u || graph->node_count>KG_MAX_NODES ||
        graph->edge_count>KG_MAX_EDGES || declared_nodes!=graph->node_count ||
        declared_edges!=graph->edge_count || array_length(&p,order_token)!=graph->node_count) {
        result=KG_LIMIT_EXCEEDED; set_error(error_text,error_capacity,"Graph counts exceed limits or disagree with the source manifest."); goto done;
    }
    for (i=0u;i<graph->node_count;++i) {
        size_t item,j;
        if (!array_item(&p,nodes_token,i,&item) || p.tokens[item].type!=JT_OBJECT ||
            !get_string(&p,item,"id",graph->nodes[i].id,sizeof(graph->nodes[i].id)) ||
            !get_string(&p,item,"kind",graph->nodes[i].kind,sizeof(graph->nodes[i].kind)) ||
            !get_string(&p,item,"evidence_status",graph->nodes[i].evidence_status,sizeof(graph->nodes[i].evidence_status)) ||
            !get_string(&p,item,"source",graph->nodes[i].source,sizeof(graph->nodes[i].source)) ||
            !get_string(&p,item,"proof_reference",graph->nodes[i].proof_reference,sizeof(graph->nodes[i].proof_reference))) {
            result=KG_SCHEMA_MISMATCH; set_error(error_text,error_capacity,"A claim node is missing a required field or exceeds its field limit."); goto done;
        }
        for (j=0u;j<i;++j) if (strcmp(graph->nodes[j].id,graph->nodes[i].id)==0) {
            result=KG_DUPLICATE_NODE; set_error(error_text,error_capacity,"The graph has duplicate claim IDs."); goto done;
        }
    }
    for (i=0u;i<graph->edge_count;++i) {
        size_t item; char from_id[KG_ID_BYTES],to_id[KG_ID_BYTES];
        int from,to;
        if (!array_item(&p,edges_token,i,&item) || p.tokens[item].type!=JT_OBJECT ||
            !get_string(&p,item,"from",from_id,sizeof(from_id)) ||
            !get_string(&p,item,"to",to_id,sizeof(to_id)) ||
            !get_string(&p,item,"relation",graph->edges[i].relation,sizeof(graph->edges[i].relation)) ||
            strcmp(graph->edges[i].relation,"registry_dependency_reference")!=0) {
            result=KG_SCHEMA_MISMATCH; set_error(error_text,error_capacity,"A dependency edge has an unsupported relation or invalid fields."); goto done;
        }
        from=find_index(graph,from_id); to=find_index(graph,to_id);
        if (from<0 || to<0) {
            result=KG_MISSING_ENDPOINT; set_error(error_text,error_capacity,"A dependency edge refers to a missing claim ID."); goto done;
        }
        graph->edges[i].from_index=(uint16_t)from;
        graph->edges[i].to_index=(uint16_t)to;
        ++graph->nodes[(size_t)from].dependent_count;
        ++graph->nodes[(size_t)to].dependency_count;
    }
    for (i=0u;i<graph->node_count;++i) {
        size_t item; char id[KG_ID_BYTES]; int node;
        if (!array_item(&p,order_token,i,&item) || !copy_string(&p,item,id,sizeof(id))) {
            result=KG_TOPOLOGY_INVALID; set_error(error_text,error_capacity,"The topological order contains an invalid ID."); goto done;
        }
        node=find_index(graph,id);
        if (node<0 || graph->nodes[(size_t)node].topological_rank!=0u) {
            result=KG_TOPOLOGY_INVALID; set_error(error_text,error_capacity,"The topological order contains an unknown or duplicate ID."); goto done;
        }
        graph->nodes[(size_t)node].topological_rank=(uint32_t)i+1u;
    }
    graph->unique_node_ids=1; graph->every_edge_endpoint_exists=1;
    graph->acyclic=1; graph->topological_order_valid=1;
    for (i=0u;i<graph->edge_count;++i) {
        const kg_claim_edge *edge=&graph->edges[i];
        if (graph->nodes[edge->from_index].topological_rank>=graph->nodes[edge->to_index].topological_rank) {
            graph->acyclic=0; graph->topological_order_valid=0;
            result=KG_TOPOLOGY_INVALID; set_error(error_text,error_capacity,"The source topological order conflicts with a dependency edge."); goto done;
        }
    }
    {
        int flag;
        if (!get_bool(&p,validation_token,"unique_node_ids",&flag) || !flag ||
            !get_bool(&p,validation_token,"every_edge_endpoint_exists",&flag) || !flag ||
            !get_bool(&p,validation_token,"acyclic",&flag) || !flag ||
            !get_bool(&p,validation_token,"topological_order_valid",&flag) || !flag) {
            result=KG_SCHEMA_MISMATCH; set_error(error_text,error_capacity,"The source graph does not declare all structural checks true."); goto done;
        }
    }
    set_error(error_text,error_capacity,"");
    result=KG_OK;
done:
    if (result==KG_JSON_INVALID) set_error(error_text,error_capacity,"Malformed JSON or parser limit exceeded.");
    free(p.tokens);
    return result;
}

int kg_claim_graph_find_node(const kg_claim_graph *graph, const char *claim_id)
{
    if (graph==NULL || claim_id==NULL) return -1;
    return find_index(graph,claim_id);
}

size_t kg_claim_graph_count_status(const kg_claim_graph *graph, const char *status)
{
    size_t i,count=0u;
    if (graph==NULL || status==NULL) return 0u;
    for(i=0u;i<graph->node_count;++i) if(strcmp(graph->nodes[i].evidence_status,status)==0) ++count;
    return count;
}
