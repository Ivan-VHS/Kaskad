import unittest

from kaskad_k3.agency import (
    ResearchAgencyError, ResearchOperation, ResearchWorkspace,
)


class ResearchAgencyTests(unittest.TestCase):
    def test_revisions_preview_and_restore(self):
        ws = ResearchWorkspace({"claim:K3-1": {"status": "conjecture"}})
        first = ws.commit({"claim:K3-1": {"status": "under-review"}},
                          author="reviewer", reason="opened review", at_ms=5)
        token = ws.preview({"claim:K3-1": {"status": "proved"}}, expected_revision=first)
        self.assertEqual(ws.state["claim:K3-1"]["status"], "under-review")
        ws.apply_preview(token, author="reviewer", at_ms=8)
        ws.undo_to(first, author="reviewer", at_ms=9)
        self.assertEqual(ws.state["claim:K3-1"]["status"], "under-review")
        self.assertEqual(len(ws.timeline()), 4)

    def test_stale_preview_is_rejected(self):
        ws = ResearchWorkspace({"x": 1})
        token = ws.preview({"x": 2})
        ws.commit({"x": 3}, author="a", reason="new edit", at_ms=1)
        with self.assertRaises(ResearchAgencyError):
            ws.apply_preview(token, author="a", at_ms=2)

    def test_export_import_and_hash(self):
        ws = ResearchWorkspace({"formula": "K3"})
        ws.commit({"source": "paper-1"}, author="a", reason="cite", at_ms=2)
        restored = ResearchWorkspace.import_open(ws.export_open())
        self.assertEqual(restored.state, ws.state)
        with self.assertRaises(ResearchAgencyError):
            ResearchWorkspace.import_open(ws.export_open().replace('"K3"', '"bad"'))

    def test_explanations_keep_evidence_sources(self):
        report = ResearchWorkspace.explain_claim("conjecture", [
            {"source_id": "calc-2", "contribution": 0.2},
            {"source_id": "proof-idea-1", "contribution": -0.8, "role": "counterexample"},
        ])
        self.assertEqual(report["strongest_source"], "proof-idea-1")
        self.assertIsNotNone(report["warning"])

    def test_merge_privacy_context_and_attention(self):
        ws = ResearchWorkspace()
        merged = ws.merge_operations([
            ResearchOperation("claim-1", "draft-B", "zoe", 4),
            ResearchOperation("claim-1", "draft-A", "amy", 4),
        ])
        self.assertEqual(merged["claim-1"], "draft-B")
        ws.privacy_receipt(subject="s1", data_class="search-query", purpose="local lookup",
                           destination="local", at_ms=10)
        ws.remember_context("topic", "K3 radix", subject="s1", scope="kaskad", expires_ms=20)
        self.assertEqual(ws.recall_context("topic", scope="kaskad", now_ms=15), "K3 radix")
        self.assertEqual(ws.admit_review_notice("n1", "day", 1), "deliver")
        self.assertEqual(ws.admit_review_notice("n2", "day", 1), "defer")
        ws.forget_subject("s1")
        self.assertEqual(ws.privacy_report("s1"), [])
        self.assertIsNone(ws.recall_context("topic", scope="kaskad", now_ms=15))

    def test_extension_is_bounded_and_read_only_vocabulary(self):
        manifest = {"schema": "kaskad.research-extension.v1",
                    "capabilities": ["research.read"],
                    "actions": ["read_claim", "compare_evidence"]}
        self.assertEqual(ResearchWorkspace.validate_extension(
            manifest, {"research.read"}), ("read_claim", "compare_evidence"))
        manifest["actions"].append("edit_kernel")
        with self.assertRaises(ResearchAgencyError):
            ResearchWorkspace.validate_extension(manifest, {"research.read"})


if __name__ == "__main__":
    unittest.main()
