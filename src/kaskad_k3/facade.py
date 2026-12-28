"""Four stable application entry points over Kaskad's canonical research services.

The facade delegates to the existing exact-arithmetic, computation-plan and
research-ledger implementations. It does not promote finite computation to
proof status.
"""
from __future__ import annotations

from typing import Any

from .computation_pipeline import ComputationPlan, PlanValidation, validate_plan
from .research_ledger import Evidence, Hypothesis, ResearchLedger
from .workbench import calculate


def calculate_exact(left: str, right: str, operation: str) -> dict[str, Any]:
    """Run a bounded exact K3 workbench operation."""
    return calculate(left, right, operation)


def validate_computation_plan(plan: ComputationPlan) -> PlanValidation:
    """Validate a deterministic, resource-bounded computation plan."""
    return validate_plan(plan)


def register_hypothesis(
    ledger: ResearchLedger,
    hypothesis_id: str,
    statement: str,
    scope: str,
    *,
    created_at_utc: str,
    status: str = "proposed",
) -> Hypothesis:
    """Register a hypothesis without automatically changing its epistemic state."""
    return ledger.add_hypothesis(
        hypothesis_id,
        statement,
        scope,
        created_at_utc=created_at_utc,
        status=status,
    )


def attach_evidence(
    ledger: ResearchLedger,
    evidence_id: str,
    hypothesis_id: str,
    *,
    relation: str,
    source_ref: str,
    source_sha256: str,
    method_ref: str,
    observed_at_utc: str,
    measurement_state: str = "measured",
    uncertainty: float | None = None,
) -> Evidence:
    """Attach provenance-bearing evidence to an existing hypothesis."""
    return ledger.add_evidence(
        evidence_id,
        hypothesis_id,
        relation=relation,
        source_ref=source_ref,
        source_sha256=source_sha256,
        method_ref=method_ref,
        observed_at_utc=observed_at_utc,
        measurement_state=measurement_state,
        uncertainty=uncertainty,
    )
