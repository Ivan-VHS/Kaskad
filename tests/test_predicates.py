from __future__ import annotations

import unittest

from kaskad_core import (
    CascadeConvergenceError,
    CascadeEngine,
    DomainDescriptor,
    DomainKind,
    EdgeKind,
    GraphEdge,
    GraphLimits,
    GraphNode,
    GraphValidationError,
    PredicateGraph,
    compile_graph,
    validate_graph,
)


class PredicateEngineTests(unittest.TestCase):
    def test_plan_hash_and_strata_are_independent_of_input_order(self) -> None:
        first = PredicateGraph(
            nodes=(GraphNode("b"), GraphNode("a"), GraphNode("c")),
            edges=(GraphEdge("a", "b"), GraphEdge("b", "c")),
        )
        second = PredicateGraph(
            nodes=(GraphNode("c"), GraphNode("a"), GraphNode("b")),
            edges=(GraphEdge("b", "c"), GraphEdge("a", "b")),
        )
        plan_a = compile_graph(first)
        plan_b = compile_graph(second)
        self.assertEqual(plan_a.graph_hash, plan_b.graph_hash)
        self.assertEqual(plan_a.components, (("a",), ("b",), ("c",)))
        payload = plan_a.to_dict()
        self.assertEqual(payload["schema"], "kaskad.predicate-plan.v1")
        self.assertEqual(payload["graph_schema"], "kaskad.predicate-graph.v1")
        self.assertEqual(payload["graph_hash"], plan_a.graph_hash)

    def test_dag_execution_uses_data_edges_in_order(self) -> None:
        graph = PredicateGraph(
            nodes=(GraphNode("source"), GraphNode("double"), GraphNode("plus")),
            edges=(
                GraphEdge("source", "double", EdgeKind.DATA),
                GraphEdge("double", "plus", EdgeKind.DATA),
            ),
        )
        plan = compile_graph(graph)
        engine = CascadeEngine()

        def evaluate(node, incoming, external):
            if node.uid == "source":
                return external["seed"]
            if node.uid == "double":
                return incoming["source"] * 2
            return incoming["double"] + 1

        result = engine.run(plan, evaluate, external_inputs={"seed": 20})
        self.assertEqual(dict(result.values), {"source": 20, "double": 40, "plus": 41})
        self.assertEqual(result.executed, ("source", "double", "plus"))
        self.assertEqual(result.epoch, 1)

    def test_guard_and_fallback_edges_fail_closed(self) -> None:
        graph = PredicateGraph(
            nodes=(GraphNode("condition"), GraphNode("normal"), GraphNode("fallback")),
            edges=(
                GraphEdge("condition", "normal", EdgeKind.GUARD),
                GraphEdge("condition", "fallback", EdgeKind.FALLBACK),
            ),
        )
        plan = compile_graph(graph)
        result = CascadeEngine().run(
            plan,
            lambda node, _incoming, _external: {
                "condition": False, "normal": "unsafe", "fallback": "safe"
            }[node.uid],
        )
        self.assertEqual(dict(result.values), {"condition": False, "fallback": "safe"})
        self.assertEqual(result.skipped, ("normal",))

    def test_modular_residue_gate(self) -> None:
        domain = DomainDescriptor("ring17", DomainKind.RING_ZM, 17)
        graph = PredicateGraph(
            nodes=(GraphNode("phase"), GraphNode("commit")),
            edges=(GraphEdge("phase", "commit", EdgeKind.MOD_RESIDUE, "ring17", 3),),
            domains=(domain,),
        )
        plan = compile_graph(graph)
        result = CascadeEngine().run(
            plan,
            lambda node, _incoming, external: 20 if node.uid == "phase" else "commit",
        )
        self.assertEqual(dict(result.values), {"phase": 20, "commit": "commit"})

    def test_modular_residue_mismatch_skips_target(self) -> None:
        domain = DomainDescriptor("ring17", DomainKind.RING_ZM, 17)
        graph = PredicateGraph(
            nodes=(GraphNode("phase"), GraphNode("commit")),
            edges=(GraphEdge("phase", "commit", EdgeKind.MOD_RESIDUE, "ring17", 3),),
            domains=(domain,),
        )
        result = CascadeEngine().run(
            compile_graph(graph),
            lambda node, _incoming, _external: 4 if node.uid == "phase" else "no",
        )
        self.assertEqual(dict(result.values), {"phase": 4})
        self.assertEqual(result.skipped, ("commit",))

    def test_cycles_require_a_budget_and_converge(self) -> None:
        invalid = PredicateGraph(
            nodes=(GraphNode("a"), GraphNode("b")),
            edges=(GraphEdge("a", "b"), GraphEdge("b", "a")),
        )
        self.assertTrue(any("step_budget" in item for item in validate_graph(invalid)))
        graph = PredicateGraph(
            nodes=(GraphNode("a", step_budget=5), GraphNode("b", step_budget=5)),
            edges=(GraphEdge("a", "b"), GraphEdge("b", "a")),
        )
        plan = compile_graph(graph)
        result = CascadeEngine().run(
            plan,
            lambda node, _incoming, _external: True,
        )
        self.assertEqual(dict(result.values), {"a": True, "b": True})
        self.assertEqual(result.iterations, 2)

    def test_non_convergent_scc_does_not_commit(self) -> None:
        graph = PredicateGraph(
            nodes=(GraphNode("toggle", step_budget=3),),
            edges=(GraphEdge("toggle", "toggle"),),
        )
        engine = CascadeEngine()
        with self.assertRaises(CascadeConvergenceError):
            engine.run(
                compile_graph(graph),
                lambda _node, incoming, _external: not bool(incoming.get("toggle", False)),
            )
        self.assertEqual(engine.epoch, 0)
        self.assertEqual(dict(engine.snapshot), {})

    def test_invalidation_wave_is_transitive_and_transactional(self) -> None:
        graph = PredicateGraph(
            nodes=(GraphNode("source"), GraphNode("view"), GraphNode("cache")),
            edges=(
                GraphEdge("source", "view", EdgeKind.INVALIDATE),
                GraphEdge("view", "cache", EdgeKind.INVALIDATE),
            ),
        )
        plan = compile_graph(graph)
        engine = CascadeEngine()
        engine.run(plan, lambda node, _incoming, external: external.get(node.uid, 0))
        result = engine.run(plan, lambda node, _incoming, external: external.get(node.uid, 0),
                            external_inputs={"source": 1})
        self.assertEqual(result.invalidated, ("cache", "view"))

    def test_finite_ring_and_extension_field_operations(self) -> None:
        ring = DomainDescriptor("r17", DomainKind.RING_ZM, 17)
        self.assertEqual(ring.add(16, 2), 1)
        self.assertEqual(ring.multiply(8, 9), 4)

        field = DomainDescriptor(
            "gf8", DomainKind.FIELD_GF, 2, degree=3,
            extension_polynomial=(1, 1, 0, 1),
        )
        self.assertEqual(field.add(3, 5), 6)
        self.assertEqual(field.multiply(3, 5), 4)

    def test_reducible_extension_polynomial_is_rejected(self) -> None:
        domain = DomainDescriptor(
            "bad-field", DomainKind.FIELD_GF, 2, degree=3,
            extension_polynomial=(1, 0, 0, 1),
        )
        self.assertTrue(any("irreducible" in item for item in domain.validate()))

    def test_graph_limits_and_dangling_edges_are_rejected(self) -> None:
        graph = PredicateGraph(
            nodes=(GraphNode("a"),),
            edges=(GraphEdge("a", "missing"),),
        )
        self.assertTrue(any("dangling edge" in item for item in validate_graph(graph)))
        with self.assertRaises(GraphValidationError):
            compile_graph(graph, GraphLimits(max_nodes=1, max_edges=1))

    def test_domain_extension_and_residue_constraints(self) -> None:
        field = DomainDescriptor(
            "gf8", DomainKind.FIELD_GF, 2, degree=3,
            extension_polynomial=(1, 1, 0, 1),
        )
        graph = PredicateGraph(
            nodes=(GraphNode("a"), GraphNode("b")),
            edges=(GraphEdge("a", "b", EdgeKind.MOD_RESIDUE, "gf8", 1),),
            domains=(field,),
        )
        self.assertTrue(any("prime field" in item for item in validate_graph(graph)))


if __name__ == "__main__":
    unittest.main()
