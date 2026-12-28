from __future__ import annotations

import unittest

from kaskad_k3.computation_pipeline import ComputationPlan, ComputationTask
from kaskad_k3.facade import FacadeError, execute
from kaskad_k3.research_ledger import ResearchLedger


class UnifiedFacadeTests(unittest.TestCase):
    def test_single_entry_calculates_exact_k3(self) -> None:
        result = execute("calculate", left="1", right="2", operation="add")
        self.assertEqual(result["schema"], "kaskad.workbench-result.v1")
        self.assertTrue(result["ok"])
        self.assertEqual(result["operation"], "add")

    def test_single_entry_validates_a_bounded_plan(self) -> None:
        plan = ComputationPlan(
            plan_id="plan-01",
            purpose="unified facade test",
            created_at_utc="2026-12-28T00:00:00Z",
            inputs=(),
            tasks=(
                ComputationTask(
                    task_id="task-01",
                    kind="exact_arithmetic",
                    operation="identity",
                    dependencies=(),
                    input_refs=(),
                    parameters={"value": 1},
                ),
            ),
            root_claim_ref="claim-01",
            assumptions=("finite fixture",),
        )
        result = execute("validate_plan", plan=plan)
        self.assertTrue(result["valid"])
        self.assertEqual(result["topological_order"], ("task-01",))
        self.assertTrue(result["plan_sha256"])

    def test_single_entry_owns_the_research_ledger_lifecycle(self) -> None:
        ledger = ResearchLedger()
        hypothesis = execute(
            "ledger.add_hypothesis",
            ledger=ledger,
            hypothesis_id="claim-01",
            statement="A bounded test statement.",
            scope="finite-domain",
            created_at_utc="2026-12-28T00:00:00Z",
        )
        self.assertEqual(hypothesis["status"], "proposed")

        evidence = execute(
            "ledger.add_evidence",
            ledger=ledger,
            evidence_id="evidence-01",
            hypothesis_id="claim-01",
            relation="contextualizes",
            source_ref="source-01",
            source_sha256="a" * 64,
            method_ref="method-01",
            observed_at_utc="2026-12-28T00:00:00Z",
            measurement_state="simulated",
        )
        self.assertEqual(evidence["hypothesis_id"], "claim-01")
        self.assertTrue(execute("ledger.verify_chain", ledger=ledger))
        self.assertEqual(
            execute("ledger.snapshot", ledger=ledger)["schema"],
            "kaskad.research-ledger.v1",
        )
        attached = execute(
            "ledger.evidence_for", ledger=ledger, hypothesis_id="claim-01"
        )
        self.assertEqual(attached[0]["evidence_id"], "evidence-01")

    def test_single_entry_rejects_unknown_operations_and_bad_envelopes(self) -> None:
        with self.assertRaises(FacadeError):
            execute("does_not_exist")
        with self.assertRaises(FacadeError):
            execute("validate_plan", plan={})


if __name__ == "__main__":
    unittest.main()
