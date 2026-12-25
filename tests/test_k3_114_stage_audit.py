from __future__ import annotations

import copy
import unittest

from scripts.validate_k3_114_stage_plan import validate_execution_ledger


def make_ledger() -> tuple[dict, dict]:
    stages = [
        {
            "stage_id": f"K3-ETM-S{i:03d}",
            "ordinal": i,
            "workstream": f"Workstream {((i - 1) // 6) + 1:02d}",
            "title": f"Stage {i}",
            "action": "Perform a bounded action and record evidence.",
            "deliverable": f"evidence for stage {i}",
            "exit_criterion": "Reviewable artifact pinned to a commit.",
            "required_for_all_models": True,
        }
        for i in range(1, 115)
    ]
    models = []
    for i in range(1, 26):
        models.append({
            "model_id": f"K3-M{i:02d}",
            "completed_stage_ids": list(range(1, 7)),
            "captured_pending_review_stage_ids": list(range(7, 13)),
            "not_started_stage_range": [13, 114],
            "next_stage_id": "K3-ETM-S013",
            "model_specific_blockers": "Formal model-specific proof obligations remain.",
            "proof_status": "not_proved",
            "implementation_status": "not_implemented",
            "independent_review_status": "not_reviewed",
        })
    plan = {
        "schema_version": "1.0.0",
        "plan_id": "K3-ETM-114",
        "catalogue_id": "K3-ETM-25",
        "stage_count": 114,
        "workstream_count": 19,
        "models_count": 25,
        "total_model_stage_cells": 2850,
        "stages": stages,
        "model_progress": copy.deepcopy(models),
    }
    status = {
        "schema_version": "1.0.0",
        "status_id": "K3-ETM-114-STATUS",
        "plan_id": "K3-ETM-114",
        "catalogue_id": "K3-ETM-25",
        "completion_summary": {
            "models": 25,
            "stages_per_model": 114,
            "total_model_stage_cells": 2850,
            "completed_cells": 150,
            "captured_pending_review_cells": 150,
            "not_started_cells": 2550,
            "completed_fraction": 150 / 2850,
            "proven_models": 0,
            "implemented_models": 0,
            "independently_reviewed_models": 0,
        },
        "status_semantics": {"proof_status": "The stage ledger does not establish mathematical proof."},
        "model_progress": copy.deepcopy(models),
    }
    return plan, status


class K3ExtendedStageAuditTests(unittest.TestCase):
    def test_valid_114_stage_ledger_is_consistent(self) -> None:
        plan, status = make_ledger()
        report = validate_execution_ledger(plan, status)
        self.assertTrue(report["ok"], report["errors"])
        self.assertEqual(report["stages"], 114)
        self.assertEqual(report["models"], 25)
        self.assertEqual(report["total_model_stage_cells"], 2850)
        self.assertEqual(report["completed_cells"], 150)
        self.assertFalse(report["mathematical_proof_claimed"])

    def test_duplicate_stage_id_is_rejected(self) -> None:
        plan, status = make_ledger()
        plan["stages"][1]["stage_id"] = plan["stages"][0]["stage_id"]
        report = validate_execution_ledger(plan, status)
        self.assertFalse(report["ok"])
        self.assertTrue(any("duplicate stage_id" in error for error in report["errors"]))

    def test_stage_ordinal_gap_is_rejected(self) -> None:
        plan, status = make_ledger()
        plan["stages"][1]["ordinal"] = 1
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("duplicate stage ordinal" in error for error in report["errors"]))
        self.assertTrue(any("cover 1 through 114" in error for error in report["errors"]))

    def test_stage_progress_overlap_is_rejected(self) -> None:
        plan, status = make_ledger()
        plan["model_progress"][0]["captured_pending_review_stage_ids"].append(3)
        status["model_progress"][0]["captured_pending_review_stage_ids"].append(3)
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("both completed and pending review" in error for error in report["errors"]))

    def test_unaccounted_stage_is_rejected(self) -> None:
        plan, status = make_ledger()
        plan["model_progress"][0]["not_started_stage_range"] = [14, 114]
        status["model_progress"][0]["not_started_stage_range"] = [14, 114]
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("does not account for stage ordinals" in error for error in report["errors"]))

    def test_stale_aggregate_summary_is_rejected(self) -> None:
        plan, status = make_ledger()
        status["completion_summary"]["completed_cells"] = 151
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("completed_cells must be 150" in error for error in report["errors"]))

    def test_plan_and_snapshot_cannot_disagree(self) -> None:
        plan, status = make_ledger()
        status["model_progress"][0]["proof_status"] = "proved"
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("differs between plan and status snapshot" in error for error in report["errors"]))

    def test_next_stage_must_match_first_open_ordinal(self) -> None:
        plan, status = make_ledger()
        plan["model_progress"][0]["next_stage_id"] = "K3-ETM-S014"
        status["model_progress"][0]["next_stage_id"] = "K3-ETM-S014"
        report = validate_execution_ledger(plan, status)
        self.assertTrue(any("next_stage_id" in error for error in report["errors"]))

    def test_proof_status_is_not_inferred_from_completed_intake(self) -> None:
        plan, status = make_ledger()
        report = validate_execution_ledger(plan, status)
        self.assertEqual(report["completed_cells"], 150)
        self.assertEqual(report["proven_models"], 0)
        self.assertFalse(report["mathematical_proof_claimed"])


if __name__ == "__main__":
    unittest.main()
