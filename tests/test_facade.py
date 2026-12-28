from __future__ import annotations

from kaskad_k3.computation_pipeline import ComputationPlan, ComputationTask
from kaskad_k3.research_ledger import ResearchLedger
from kaskad_k3.facade import (
    attach_evidence,
    calculate_exact,
    register_hypothesis,
    validate_computation_plan,
)


def test_calculation_facade_uses_exact_workbench_service() -> None:
    result = calculate_exact("1", "2", "add")
    assert result["schema"] == "kaskad.workbench-result.v1"
    assert result["ok"] is True
    assert result["operation"] == "add"


def test_computation_facade_preserves_resource_and_graph_validation() -> None:
    plan = ComputationPlan(
        plan_id="plan-01",
        purpose="facade contract test",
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
        assumptions=("test is finite",),
    )
    report = validate_computation_plan(plan)
    assert report.valid
    assert report.topological_order == ("task-01",)
    assert report.plan_sha256


def test_research_facade_keeps_evidence_and_review_separate() -> None:
    ledger = ResearchLedger()
    hypothesis = register_hypothesis(
        ledger,
        "claim-01",
        "A bounded test statement.",
        "finite-domain",
        created_at_utc="2026-12-28T00:00:00Z",
    )
    evidence = attach_evidence(
        ledger,
        "evidence-01",
        hypothesis.hypothesis_id,
        relation="contextualizes",
        source_ref="source-01",
        source_sha256="a" * 64,
        method_ref="method-01",
        observed_at_utc="2026-12-28T00:00:00Z",
        measurement_state="simulated",
    )
    assert evidence.hypothesis_id == hypothesis.hypothesis_id
    assert hypothesis.status == "proposed"
    assert ledger.verify_chain()
