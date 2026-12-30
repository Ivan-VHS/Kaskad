"""Durable, integrity-checked persistence for the Kaskad research ledger."""
from __future__ import annotations

import json
import os
import tempfile
from pathlib import Path
from typing import Any

from .research_ledger import ResearchLedger, SCHEMA


class ResearchStoreError(ValueError):
    """A stored research ledger is malformed or fails its integrity checks."""


def load_ledger(path: Path) -> ResearchLedger:
    """Load and replay a ledger snapshot; never trust persisted event hashes blindly."""
    source = Path(path)
    if not source.exists():
        return ResearchLedger()
    try:
        payload = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ResearchStoreError(f"Cannot read research ledger: {exc}") from exc
    if not isinstance(payload, dict) or payload.get("schema") != SCHEMA:
        raise ResearchStoreError("Unsupported research ledger schema.")
    events = payload.get("events")
    if not isinstance(events, list) or len(events) > 100_000:
        raise ResearchStoreError("Research ledger events must be a list of at most 100000 entries.")

    ledger = ResearchLedger()
    for index, event in enumerate(events, start=1):
        if not isinstance(event, dict) or event.get("sequence") != index:
            raise ResearchStoreError(f"Invalid event sequence at record {index}.")
        kind = event.get("event_type")
        data = event.get("payload")
        if not isinstance(data, dict):
            raise ResearchStoreError(f"Invalid payload at event {index}.")
        try:
            if kind == "hypothesis.created":
                hypothesis_data = dict(data)
                # Revision is persisted in the immutable event payload but is
                # reconstructed by the ordered review events during replay.
                hypothesis_data.pop("revision", None)
                ledger.add_hypothesis(**hypothesis_data)
            elif kind == "evidence.attached":
                ledger.add_evidence(**data)
            elif kind == "hypothesis.reviewed":
                ledger.review_hypothesis(
                    data["hypothesis_id"],
                    data["to"],
                    reason=data["reason"],
                    reviewed_at_utc=data["reviewed_at_utc"],
                )
            elif kind == "sample.assessed":
                # Scope is an immutable record field with a schema default,
                # not a caller-supplied mutation parameter.
                sample_data = dict(data)
                sample_data.pop("scope", None)
                ledger.add_sample_assessment(**sample_data)
            else:
                raise ResearchStoreError(f"Unknown research ledger event type: {kind!r}.")
        except (KeyError, TypeError, ValueError) as exc:
            if isinstance(exc, ResearchStoreError):
                raise
            raise ResearchStoreError(f"Invalid event {index}: {exc}") from exc

    rebuilt = ledger.snapshot()
    if not ledger.verify_chain():
        raise ResearchStoreError("Replayed research ledger failed chain verification.")
    if rebuilt != payload:
        raise ResearchStoreError("Stored research ledger does not match its replayed event chain or snapshot digest.")
    return ledger


def save_ledger(ledger: ResearchLedger, path: Path) -> dict[str, Any]:
    """Atomically persist a verified ledger snapshot and return its receipt."""
    if not isinstance(ledger, ResearchLedger) or not ledger.verify_chain():
        raise ResearchStoreError("Only a verified ResearchLedger can be saved.")
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    snapshot = ledger.snapshot()
    temporary: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            prefix=".kaskad-ledger-",
            suffix=".tmp",
            dir=destination.parent,
            delete=False,
        ) as stream:
            temporary = Path(stream.name)
            json.dump(snapshot, stream, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, destination)
        temporary = None
    except (OSError, TypeError, ValueError) as exc:
        raise ResearchStoreError(f"Cannot save research ledger: {exc}") from exc
    finally:
        if temporary is not None:
            try:
                temporary.unlink(missing_ok=True)
            except OSError:
                pass
    return {
        "schema": "kaskad.research-ledger-receipt.v1",
        "path": str(destination),
        "event_count": len(snapshot["events"]),
        "head_sha256": snapshot["head_sha256"],
        "snapshot_sha256": snapshot["snapshot_sha256"],
        "chain_verified": True,
    }


__all__ = ["ResearchStoreError", "load_ledger", "save_ledger"]
