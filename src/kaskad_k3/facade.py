"""Single command entry point for Kaskad's arithmetic and research workflow.

The dispatcher preserves the existing exact-arithmetic, plan-validation and
event-ledger implementations while giving clients one stable public call.
"""
from __future__ import annotations

from dataclasses import asdict, is_dataclass
from typing import Any, Mapping

from .computation_pipeline import ComputationPlan, validate_plan
from .research_ledger import ResearchLedger
from .workbench import calculate


class FacadeError(ValueError):
    """Invalid facade operation or missing command arguments."""


def execute(command: str, /, **arguments: Any) -> Any:
    """Execute one supported Kaskad command through the unified facade.

    Supported commands:
      - calculate: left, right, operation
      - validate_plan: plan
      - ledger.add_hypothesis / ledger.add_evidence / ledger.review_hypothesis
      - ledger.add_sample_assessment / ledger.evidence_for
      - ledger.verify_chain / ledger.snapshot

    Domain validation and proof/evidence boundaries remain owned by the
    canonical services. This dispatcher only validates the command envelope.
    """
    if not isinstance(command, str) or not command.strip():
        raise FacadeError("command must be a non-empty string")

    if command == "calculate":
        try:
            return calculate(
                arguments["left"],
                arguments["right"],
                arguments["operation"],
            )
        except KeyError as exc:
            raise FacadeError(f"calculate missing argument: {exc.args[0]}") from exc

    if command == "validate_plan":
        plan = arguments.get("plan")
        if not isinstance(plan, ComputationPlan):
            raise FacadeError("validate_plan requires a ComputationPlan")
        return validate_plan(plan).to_dict()

    ledger_commands = {
        "ledger.add_hypothesis",
        "ledger.add_evidence",
        "ledger.review_hypothesis",
        "ledger.add_sample_assessment",
        "ledger.evidence_for",
        "ledger.verify_chain",
        "ledger.snapshot",
    }
    if command not in ledger_commands:
        raise FacadeError(f"unsupported command: {command}")

    ledger = arguments.get("ledger")
    if not isinstance(ledger, ResearchLedger):
        raise FacadeError(f"{command} requires a ResearchLedger")

    payload: Mapping[str, Any] = {
        key: value for key, value in arguments.items() if key != "ledger"
    }
    try:
        if command == "ledger.add_hypothesis":
            result = ledger.add_hypothesis(**payload)
        elif command == "ledger.add_evidence":
            result = ledger.add_evidence(**payload)
        elif command == "ledger.review_hypothesis":
            result = ledger.review_hypothesis(**payload)
        elif command == "ledger.add_sample_assessment":
            result = ledger.add_sample_assessment(**payload)
        elif command == "ledger.evidence_for":
            result = ledger.evidence_for(**payload)
        elif command == "ledger.verify_chain":
            if payload:
                raise FacadeError("ledger.verify_chain accepts no extra arguments")
            return ledger.verify_chain()
        else:
            if payload:
                raise FacadeError("ledger.snapshot accepts no extra arguments")
            return ledger.snapshot()
    except TypeError as exc:
        raise FacadeError(f"{command} argument contract: {exc}") from exc

    if isinstance(result, list):
        return [asdict(item) if is_dataclass(item) else item for item in result]
    return asdict(result) if is_dataclass(result) else result
