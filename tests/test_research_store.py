from __future__ import annotations

import json
from pathlib import Path

import pytest

from kaskad_k3.research_ledger import ResearchLedger
from kaskad_k3.research_store import ResearchStoreError, load_ledger, save_ledger


STAMP = "2026-12-30T10:00:00Z"
SOURCE_HASH = "a" * 64


def populated_ledger() -> ResearchLedger:
    ledger = ResearchLedger()
    ledger.add_hypothesis(
        "k3.claim.example",
        "A sample statement whose status is explicitly reviewed.",
        "Finite test domain only.",
        created_at_utc=STAMP,
    )
    ledger.add_evidence(
        "k3.evidence.example",
        "k3.claim.example",
        relation="supports",
        source_ref="source.fixture",
        source_sha256=SOURCE_HASH,
        method_ref="method.exact-enumeration",
        observed_at_utc=STAMP,
        measurement_state="simulated",
        uncertainty=0.0,
    )
    ledger.review_hypothesis(
        "k3.claim.example",
        "contested",
        reason="The evidence is limited to the declared finite domain.",
        reviewed_at_utc=STAMP,
    )
    ledger.add_sample_assessment(
        "sample.fixture",
        "protocol.fixture",
        "INDETERMINATE",
        measured_at_utc=STAMP,
        metric_values={"coverage": 0.75, "mismatch_count": 1},
        source_sha256=SOURCE_HASH,
    )
    return ledger


def test_save_and_replay_preserves_all_records_and_chain(tmp_path: Path) -> None:
    expected = populated_ledger()
    path = tmp_path / "research-ledger.v1.json"

    receipt = save_ledger(expected, path)
    actual = load_ledger(path)

    assert receipt["chain_verified"] is True
    assert receipt["event_count"] == 4
    assert actual.verify_chain()
    assert actual.snapshot() == expected.snapshot()
    assert actual.hypotheses["k3.claim.example"].status == "contested"
    assert actual.samples["sample.fixture"].scope == "research_sample_quality_only"


def test_tampered_event_is_rejected_without_replaying_as_valid(tmp_path: Path) -> None:
    path = tmp_path / "research-ledger.v1.json"
    save_ledger(populated_ledger(), path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["events"][0]["payload"]["statement"] = "tampered"
    path.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(ResearchStoreError, match="does not match its replayed"):
        load_ledger(path)


def test_unknown_event_type_is_rejected(tmp_path: Path) -> None:
    path = tmp_path / "research-ledger.v1.json"
    save_ledger(populated_ledger(), path)
    payload = json.loads(path.read_text(encoding="utf-8"))
    payload["events"][0]["event_type"] = "hypothesis.promoted"
    path.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(ResearchStoreError, match="Unknown research ledger event type"):
        load_ledger(path)


def test_missing_store_starts_with_empty_verified_ledger(tmp_path: Path) -> None:
    ledger = load_ledger(tmp_path / "not-created.json")
    assert ledger.verify_chain()
    assert ledger.snapshot()["events"] == []
