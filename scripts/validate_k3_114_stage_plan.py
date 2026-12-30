#!/usr/bin/env python3
"""Audit the 25-model / 114-stage K3 execution ledger.

The validator checks bookkeeping integrity only. It does not prove a theorem,
validate a mathematical model, or infer implementation from catalogue text.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path
from typing import Any

DEFAULT_PLAN = Path("docs/K3_25_EXTENDED_MODELS_114_STAGE_PLAN.v1.json")
DEFAULT_STATUS = Path("docs/K3_25_EXTENDED_MODELS_114_STAGE_STATUS.v1.json")
EXPECTED_PLAN_ID = "K3-ETM-114"
EXPECTED_CATALOGUE_ID = "K3-ETM-25"
EXPECTED_STAGES = 114
EXPECTED_MODELS = 25
STAGE_STATE_FIELDS = (
    "completed_stage_ids",
    "captured_pending_review_stage_ids",
    "not_started_stage_range",
    "proof_status",
    "implementation_status",
    "independent_review_status",
)


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _non_empty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _load_json(path: Path) -> tuple[Any, str | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, f"file not found: {path}"
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return None, f"cannot read {path}: {error}"


def _stage_range(value: Any, label: str, errors: list[str]) -> list[int]:
    if not isinstance(value, list) or len(value) != 2:
        errors.append(f"{label} must be a [start, end] integer range")
        return []
    start, end = value
    if not _is_int(start) or not _is_int(end) or start < 1 or end > EXPECTED_STAGES or start > end:
        errors.append(f"{label} contains an invalid stage range: {value!r}")
        return []
    return list(range(start, end + 1))


def _inspect_model_progress(
    records: Any,
    label: str,
    errors: list[str],
) -> tuple[dict[str, dict[str, Any]], dict[str, int]]:
    if not isinstance(records, list):
        errors.append(f"{label} must be an array")
        return {}, {"completed": 0, "pending": 0, "not_started": 0}

    if len(records) != EXPECTED_MODELS:
        errors.append(f"{label} must contain {EXPECTED_MODELS} models; found {len(records)}")

    by_id: dict[str, dict[str, Any]] = {}
    totals = {"completed": 0, "pending": 0, "not_started": 0}
    for index, record in enumerate(records):
        prefix = f"{label}[{index}]"
        if not isinstance(record, dict):
            errors.append(f"{prefix} must be an object")
            continue

        model_id = record.get("model_id")
        if not _non_empty(model_id):
            errors.append(f"{prefix}.model_id must be a non-empty string")
            continue
        if model_id in by_id:
            errors.append(f"{label} contains duplicate model_id {model_id!r}")
            continue
        by_id[model_id] = record

        completed = record.get("completed_stage_ids")
        pending = record.get("captured_pending_review_stage_ids")
        if not isinstance(completed, list) or any(not _is_int(x) for x in completed):
            errors.append(f"{prefix}.completed_stage_ids must be an integer array")
            completed = []
        if not isinstance(pending, list) or any(not _is_int(x) for x in pending):
            errors.append(f"{prefix}.captured_pending_review_stage_ids must be an integer array")
            pending = []

        for field, values in (("completed_stage_ids", completed),
                              ("captured_pending_review_stage_ids", pending)):
            if len(values) != len(set(values)):
                errors.append(f"{prefix}.{field} contains duplicate stage ordinals")
            invalid = [x for x in values if x < 1 or x > EXPECTED_STAGES]
            if invalid:
                errors.append(f"{prefix}.{field} contains out-of-range ordinals: {invalid}")

        not_started = _stage_range(
            record.get("not_started_stage_range"),
            f"{prefix}.not_started_stage_range",
            errors,
        )
        completed_set = set(completed)
        pending_set = set(pending)
        not_started_set = set(not_started)

        if completed_set & pending_set:
            errors.append(f"{prefix} marks the same stage both completed and pending review")
        if completed_set & not_started_set:
            errors.append(f"{prefix} marks the same stage completed and not started")
        if pending_set & not_started_set:
            errors.append(f"{prefix} marks the same stage pending review and not started")

        represented = completed_set | pending_set | not_started_set
        missing = sorted(set(range(1, EXPECTED_STAGES + 1)) - represented)
        if missing:
            errors.append(f"{prefix} does not account for stage ordinals: {missing[:12]}")

        next_stage = record.get("next_stage_id")
        if not_started:
            expected_next = f"K3-ETM-S{min(not_started):03d}"
            if next_stage != expected_next:
                errors.append(
                    f"{prefix}.next_stage_id={next_stage!r}; expected {expected_next!r}"
                )
        elif next_stage not in (None, ""):
            errors.append(f"{prefix}.next_stage_id must be empty when no stages remain")

        for field in ("proof_status", "implementation_status", "independent_review_status"):
            if not _non_empty(record.get(field)):
                errors.append(f"{prefix}.{field} must be a non-empty string")
        if not _non_empty(record.get("model_specific_blockers")):
            errors.append(f"{prefix}.model_specific_blockers must explain current blockers")

        totals["completed"] += len(completed)
        totals["pending"] += len(pending)
        totals["not_started"] += len(not_started)

    if len(by_id) != EXPECTED_MODELS:
        errors.append(f"{label} has {len(by_id)} unique model ids; expected {EXPECTED_MODELS}")
    return by_id, totals


def validate_execution_ledger(plan: Any, status: Any) -> dict[str, Any]:
    errors: list[str] = []
    if not isinstance(plan, dict):
        errors.append("plan root must be an object")
        plan = {}
    if not isinstance(status, dict):
        errors.append("status root must be an object")
        status = {}

    for document, label in ((plan, "plan"), (status, "status")):
        if document.get("plan_id") != EXPECTED_PLAN_ID:
            errors.append(f"{label}.plan_id must be {EXPECTED_PLAN_ID!r}")
        if document.get("catalogue_id") != EXPECTED_CATALOGUE_ID:
            errors.append(f"{label}.catalogue_id must be {EXPECTED_CATALOGUE_ID!r}")

    if plan.get("schema_version") != "1.0.0":
        errors.append("plan.schema_version must be '1.0.0'")
    if status.get("schema_version") != "1.0.0":
        errors.append("status.schema_version must be '1.0.0'")

    for field, expected in (
        ("stage_count", EXPECTED_STAGES),
        ("workstream_count", 19),
        ("models_count", EXPECTED_MODELS),
        ("total_model_stage_cells", EXPECTED_STAGES * EXPECTED_MODELS),
    ):
        if plan.get(field) != expected:
            errors.append(f"plan.{field} must be {expected}")

    stages = plan.get("stages")
    if not isinstance(stages, list):
        errors.append("plan.stages must be an array")
        stages = []
    if len(stages) != EXPECTED_STAGES:
        errors.append(f"plan.stages must contain {EXPECTED_STAGES} entries; found {len(stages)}")

    stage_ids: set[str] = set()
    ordinals: set[int] = set()
    workstreams: set[str] = set()
    for index, stage in enumerate(stages):
        prefix = f"plan.stages[{index}]"
        if not isinstance(stage, dict):
            errors.append(f"{prefix} must be an object")
            continue
        ordinal = stage.get("ordinal")
        stage_id = stage.get("stage_id")
        if not _is_int(ordinal) or ordinal < 1 or ordinal > EXPECTED_STAGES:
            errors.append(f"{prefix}.ordinal must be an integer from 1 through {EXPECTED_STAGES}")
        else:
            if ordinal in ordinals:
                errors.append(f"duplicate stage ordinal: {ordinal}")
            ordinals.add(ordinal)
            expected_id = f"K3-ETM-S{ordinal:03d}"
            if stage_id != expected_id:
                errors.append(f"{prefix}.stage_id must be {expected_id!r}")
        if not _non_empty(stage_id):
            errors.append(f"{prefix}.stage_id must be a non-empty string")
        elif stage_id in stage_ids:
            errors.append(f"duplicate stage_id: {stage_id}")
        else:
            stage_ids.add(stage_id)
        workstream = stage.get("workstream")
        if _non_empty(workstream):
            workstreams.add(workstream)
        else:
            errors.append(f"{prefix}.workstream must be a non-empty string")
        for field in ("title", "action", "deliverable", "exit_criterion"):
            if not _non_empty(stage.get(field)):
                errors.append(f"{prefix}.{field} must be a non-empty string")

    if ordinals != set(range(1, EXPECTED_STAGES + 1)):
        errors.append("plan stage ordinals must cover 1 through 114 exactly once")
    if len(workstreams) != 19:
        errors.append(f"plan must use exactly 19 workstreams; found {len(workstreams)}")

    plan_models, plan_totals = _inspect_model_progress(
        plan.get("model_progress"), "plan.model_progress", errors
    )
    status_models, status_totals = _inspect_model_progress(
        status.get("model_progress"), "status.model_progress", errors
    )

    if set(plan_models) != set(status_models):
        errors.append("plan and status model_progress must contain the same model ids")
    else:
        for model_id in sorted(plan_models):
            plan_record = plan_models[model_id]
            status_record = status_models[model_id]
            for field in STAGE_STATE_FIELDS:
                if plan_record.get(field) != status_record.get(field):
                    errors.append(f"{model_id}.{field} differs between plan and status snapshot")

    if plan_totals != status_totals:
        errors.append("aggregate stage progress differs between plan and status snapshot")

    total_cells = EXPECTED_STAGES * EXPECTED_MODELS
    if sum(status_totals.values()) != total_cells:
        errors.append(
            f"progress totals account for {sum(status_totals.values())} cells; expected {total_cells}"
        )

    summary = status.get("completion_summary")
    if not isinstance(summary, dict):
        errors.append("status.completion_summary must be an object")
        summary = {}

    expected_counts = {
        "models": EXPECTED_MODELS,
        "stages_per_model": EXPECTED_STAGES,
        "total_model_stage_cells": total_cells,
        "completed_cells": status_totals["completed"],
        "captured_pending_review_cells": status_totals["pending"],
        "not_started_cells": status_totals["not_started"],
    }
    for field, expected in expected_counts.items():
        if summary.get(field) != expected:
            errors.append(f"status.completion_summary.{field} must be {expected}")

    fraction = summary.get("completed_fraction")
    expected_fraction = status_totals["completed"] / total_cells
    if not isinstance(fraction, (int, float)) or isinstance(fraction, bool) or not math.isclose(
        fraction, expected_fraction, rel_tol=1e-9, abs_tol=1e-12
    ):
        errors.append(
            "status.completion_summary.completed_fraction does not match completed_cells / total cells"
        )

    proof_count = sum(
        1 for record in status_models.values()
        if record.get("proof_status") in {"proved", "proven"}
    )
    implementation_count = sum(
        1 for record in status_models.values()
        if record.get("implementation_status") == "implemented"
    )
    review_count = sum(
        1 for record in status_models.values()
        if record.get("independent_review_status") in {"reviewed", "independently_reviewed"}
    )
    for field, expected in (
        ("proven_models", proof_count),
        ("implemented_models", implementation_count),
        ("independently_reviewed_models", review_count),
    ):
        if summary.get(field) != expected:
            errors.append(f"status.completion_summary.{field} must be {expected}")

    if not _non_empty(status.get("status_id")):
        errors.append("status.status_id must be a non-empty string")
    semantics = status.get("status_semantics")
    if not isinstance(semantics, dict) or not _non_empty(semantics.get("proof_status")):
        errors.append("status.status_semantics must explicitly explain proof_status")

    return {
        "schema": "kaskad.k3-extended-models-114-stage-audit.v1",
        "plan_id": EXPECTED_PLAN_ID,
        "catalogue_id": EXPECTED_CATALOGUE_ID,
        "stages": len(stages),
        "workstreams": len(workstreams),
        "models": len(status_models),
        "total_model_stage_cells": total_cells,
        "completed_cells": status_totals["completed"],
        "captured_pending_review_cells": status_totals["pending"],
        "not_started_cells": status_totals["not_started"],
        "proven_models": proof_count,
        "implemented_models": implementation_count,
        "independently_reviewed_models": review_count,
        "mathematical_proof_claimed": proof_count > 0,
        "errors": errors,
        "ok": not errors,
        "note": "Ledger integrity is not mathematical proof verification.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    parser.add_argument("--status", type=Path, default=DEFAULT_STATUS)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()

    plan, plan_error = _load_json(args.plan)
    status, status_error = _load_json(args.status)
    load_errors = [error for error in (plan_error, status_error) if error]
    report = validate_execution_ledger(plan, status)
    report["errors"] = load_errors + report["errors"]
    report["ok"] = not report["errors"]

    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    print(rendered)
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered + "\n", encoding="utf-8")
    return 1 if args.check and not report["ok"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
