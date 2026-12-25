#include "kaskad_predicate/predicate_graph.h"

#include <assert.h>
#include <stdint.h>

static void test_deterministic_topology(void)
{
    const kp_node nodes[] = {{"c", 0U}, {"a", 0U}, {"b", 0U}};
    const kp_edge edges[] = {
        {1U, 2U, KP_EDGE_DATA, 0U, 0U},
        {2U, 0U, KP_EDGE_DATA, 0U, 0U}
    };
    const kp_graph graph = {nodes, 3U, edges, 2U};
    const kp_limits limits = {8U, 16U, 4U, 4U};
    size_t ordered[3];
    kp_report report;
    assert(kp_validate_dag(&graph, &limits, ordered, 3U, &report) == KP_OK);
    assert(report.ordered_count == 3U);
    assert(ordered[0] == 1U);
    assert(ordered[1] == 2U);
    assert(ordered[2] == 0U);
}

static void test_cycle_and_duplicate_rejection(void)
{
    const kp_node nodes[] = {{"a", 0U}, {"b", 0U}};
    const kp_edge cycle[] = {
        {0U, 1U, KP_EDGE_DATA, 0U, 0U},
        {1U, 0U, KP_EDGE_DATA, 0U, 0U}
    };
    const kp_graph cyclic = {nodes, 2U, cycle, 2U};
    const kp_limits limits = {8U, 16U, 4U, 4U};
    size_t ordered[2];
    kp_report report;
    assert(kp_validate_dag(&cyclic, &limits, ordered, 2U, &report) == KP_CYCLE_UNSUPPORTED);

    {
        const kp_edge duplicate[] = {
            {0U, 1U, KP_EDGE_DATA, 0U, 0U},
            {0U, 1U, KP_EDGE_DATA, 0U, 0U}
        };
        const kp_graph graph = {nodes, 2U, duplicate, 2U};
        assert(kp_validate_dag(&graph, &limits, ordered, 2U, &report) == KP_DUPLICATE);
    }
}

static void test_modular_arithmetic_without_overflow(void)
{
    uint64_t result = 0U;
    const uint64_t maximum = UINT64_MAX;
    assert(kp_mod_add(maximum, maximum - 1U, 5U, &result) == KP_OK);
    assert(result == 3U);
    assert(kp_mod_multiply(maximum, maximum - 2U, 7U, &result) == KP_OK);
    assert(result == maximum - 14U);
    assert(kp_mod_add(1U, 2U, 3U, &result) == KP_ARITHMETIC_ERROR);
}

static void test_budget_and_output_capacity(void)
{
    const kp_node nodes[] = {{"one", 0U}};
    const kp_graph graph = {nodes, 1U, NULL, 0U};
    const kp_limits tiny = {1U, 1U, 1U, 1U};
    size_t ordered[1];
    kp_report report;
    assert(kp_validate_dag(&graph, &tiny, ordered, 0U, &report) == KP_OUTPUT_TOO_SMALL);
    assert(kp_validate_dag(&graph, &tiny, ordered, 1U, &report) == KP_OK);
}

int main(void)
{
    test_deterministic_topology();
    test_cycle_and_duplicate_rejection();
    test_modular_arithmetic_without_overflow();
    test_budget_and_output_capacity();
    return 0;
}
