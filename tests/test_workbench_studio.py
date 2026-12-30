from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "desktop"))

from workbench_studio import evaluate_k3_operation
from kaskad_k3 import K3SyntaxError, parse_k3
from kaskad_k3.workbench_studio import load_claim_registry


class K3WorkbenchOperationTests(unittest.TestCase):
    def test_addition_carry_is_rendered_as_canonical_k3(self) -> None:
        result = evaluate_k3_operation("999", "1", "add")
        self.assertEqual(result.result_text, "1k")
        self.assertEqual(result.result_value, 1000)
        self.assertEqual(result.groups, (0, 1))
        self.assertEqual(result.depth, 2)
        self.assertEqual(result.valuation, 1)

    def test_subtraction_borrow_and_negative_result(self) -> None:
        result = evaluate_k3_operation("1", "2", "subtract")
        self.assertEqual(result.result_text, "-1")
        self.assertEqual(result.result_value, -1)
        self.assertEqual(result.groups, (1,))
        self.assertEqual(result.valuation, 0)

    def test_multiplication_preserves_zero_middle_group(self) -> None:
        result = evaluate_k3_operation("1k", "1k", "multiply")
        self.assertEqual(result.result_text, "1k0k")
        self.assertEqual(result.groups, (0, 0, 1))
        self.assertEqual(result.depth, 3)

    def test_compare_uses_exact_integer_order_and_profiles_difference(self) -> None:
        result = evaluate_k3_operation("999", "1k", "compare")
        self.assertEqual(result.comparison, -1)
        self.assertEqual(result.result_text, "999 < 1k")
        self.assertEqual(result.result_value, -1)
        self.assertEqual(result.groups, (1,))

    def test_negative_zero_valuation_is_defined_by_core(self) -> None:
        result = evaluate_k3_operation("5", "5", "subtract")
        self.assertEqual(result.result_value, 0)
        self.assertEqual(result.groups, (0,))
        self.assertEqual(result.depth, 1)

    def test_parser_rejects_noncanonical_operands(self) -> None:
        with self.assertRaises(K3SyntaxError):
            evaluate_k3_operation("01k2", "1", "add")

    def test_unknown_operation_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_k3_operation("1", "1", "divide")

    def test_input_length_limit_is_reported(self) -> None:
        with self.assertRaises(ValueError):
            evaluate_k3_operation("1" * 121, "1", "add")


class CanonicalClaimRegistryTests(unittest.TestCase):
    def test_main_workbench_loads_canonical_claims_and_review_frontier(self) -> None:
        registry_path = ROOT / "docs" / "K3_CLAIM_REGISTRY.json"
        registry, frontier = load_claim_registry(registry_path)

        claims = registry["claims"]
        self.assertEqual(registry["project"], "Kaskad")
        self.assertGreaterEqual(len(claims), 140)
        self.assertEqual(len({claim["id"] for claim in claims}), len(claims))
        self.assertEqual(frontier["claim_count"], len(claims))
        self.assertEqual(
            frontier["semantics"],
            "Review ordering aid only. It does not prove claims, validate proof texts, or upgrade any mathematical evidence status.",
        )
        self.assertTrue(all(claim["evidence_status"] in registry["status_vocabulary"] for claim in claims))

    def test_claim_registry_loader_rejects_missing_dependency_targets(self) -> None:
        registry = {
            "schema_version": "1.0.0",
            "schema": "schemas/k3-claim-registry.v1.schema.json",
            "project": "Kaskad",
            "theory": "Vyunenko K3",
            "status_vocabulary": ["definition"],
            "claims": [{
                "id": "K3-DEF-X",
                "kind": "definition",
                "statement": "A sufficiently long test statement.",
                "source": "docs/test.md",
                "proof_reference": "Test fixture",
                "dependencies": ["K3-DEF-MISSING"],
                "evidence_status": "definition",
                "independent_review": "not_recorded",
            }],
        }
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "claims.json"
            path.write_text(json.dumps(registry), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "unknown claim"):
                load_claim_registry(path)


if __name__ == "__main__":
    unittest.main()
