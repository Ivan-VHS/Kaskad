from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scripts.validate_k3_claim_graph import validate_claim_graph


class ClaimGraphTests(unittest.TestCase):
    def test_valid_dag(self) -> None:
        errors, claims, edges = validate_claim_graph({
            "claims": [
                {"id": "A", "dependencies": []},
                {"id": "B", "dependencies": ["A"]},
                {"id": "C", "dependencies": ["A", "B"]},
            ]
        })
        self.assertEqual(errors, [])
        self.assertEqual(claims, 3)
        self.assertEqual(edges, 3)

    def test_unknown_reference_is_rejected(self) -> None:
        errors, _, _ = validate_claim_graph(
            {"claims": [{"id": "A", "dependencies": ["MISSING"]}]}
        )
        self.assertTrue(any("unknown claim MISSING" in error for error in errors))

    def test_duplicate_ids_are_rejected(self) -> None:
        errors, _, _ = validate_claim_graph({
            "claims": [{"id": "A", "dependencies": []},
                       {"id": "A", "dependencies": []}]
        })
        self.assertTrue(any("duplicate claim id: A" in error for error in errors))

    def test_self_dependency_is_rejected(self) -> None:
        errors, _, _ = validate_claim_graph(
            {"claims": [{"id": "A", "dependencies": ["A"]}]}
        )
        self.assertTrue(any("A depends on itself" in error for error in errors))

    def test_dependency_cycle_is_rejected(self) -> None:
        errors, _, _ = validate_claim_graph({
            "claims": [
                {"id": "A", "dependencies": ["B"]},
                {"id": "B", "dependencies": ["A"]},
            ]
        })
        self.assertTrue(any("dependency cycle detected" in error for error in errors))

    def test_repeated_dependency_is_rejected(self) -> None:
        errors, _, _ = validate_claim_graph({
            "claims": [
                {"id": "A", "dependencies": []},
                {"id": "B", "dependencies": ["A", "A"]},
            ]
        })
        self.assertTrue(any("repeats dependency A" in error for error in errors))

    def test_registry_status_vocabulary_is_enforced(self) -> None:
        document = {
            "status_vocabulary": ["definition", "theorem"],
            "claims": [{
                "id": "A", "kind": "definition", "statement": "A statement",
                "source": "docs/source.md", "proof_reference": "section 1",
                "dependencies": [], "evidence_status": "unknown",
                "independent_review": "not_recorded",
            }],
        }
        errors, _, _ = validate_claim_graph(document)
        self.assertTrue(any("evidence_status is not in status_vocabulary" in error
                            for error in errors))

    def test_registry_rejects_missing_evidence_fields(self) -> None:
        document = {
            "status_vocabulary": ["definition"],
            "claims": [{
                "id": "A", "dependencies": [], "evidence_status": "definition",
            }],
        }
        errors, _, _ = validate_claim_graph(document)
        self.assertTrue(any("A.statement" in error for error in errors))
        self.assertTrue(any("A.source" in error for error in errors))
        self.assertTrue(any("A.proof_reference" in error for error in errors))

    def test_invalid_status_vocabulary_is_rejected(self) -> None:
        errors, _, _ = validate_claim_graph({
            "status_vocabulary": ["definition", "definition"],
            "claims": [{"id": "A", "dependencies": []}],
        })
        self.assertTrue(any("status_vocabulary contains duplicate" in error
                            for error in errors))

    def test_source_references_must_resolve_inside_repository(self) -> None:
        document = {
            "status_vocabulary": ["definition"],
            "claims": [{
                "id": "A", "kind": "definition", "statement": "A statement",
                "source": "docs/source.md", "proof_reference": "section 1",
                "dependencies": [], "evidence_status": "definition",
                "independent_review": "not_recorded",
            }],
        }
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "docs").mkdir()
            (root / "docs" / "source.md").write_text("# Source\n", encoding="utf-8")
            self.assertEqual(validate_claim_graph(document, root)[0], [])
            document["claims"][0]["source"] = "docs/missing.md"
            errors, _, _ = validate_claim_graph(document, root)
            self.assertTrue(any("does not resolve" in error for error in errors))
            for unsafe in ("../outside.md", "C:/Windows/system.ini",
                           "folder\\source.md", "./docs/source.md",
                           "docs//source.md", "https://example.org/ref"):
                document["claims"][0]["source"] = unsafe
                errors, _, _ = validate_claim_graph(document, root)
                self.assertTrue(any("canonical repository-relative path" in error
                                    for error in errors), unsafe)

    def test_claim_and_dependency_ids_must_be_trimmed(self) -> None:
        errors, _, _ = validate_claim_graph({
            "claims": [
                {"id": " A ", "dependencies": []},
                {"id": "B", "dependencies": [" "]},
            ]
        })
        self.assertTrue(any("trimmed non-empty string" in error for error in errors))
        self.assertTrue(any("untrimmed dependency id" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
