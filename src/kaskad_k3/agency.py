"""Research agency primitives for Kaskad's exact, source-attributed workflows.

The module manages review state, not mathematical truth. A passing software test
or a finite experiment never upgrades a conjecture into a theorem.
"""
from __future__ import annotations

import copy
import hashlib
import json
from dataclasses import dataclass
from typing import Any, Iterable, Mapping

SCHEMA = "kaskad.research-agency.v1"


class ResearchAgencyError(ValueError):
    pass


def _dump(value: Any) -> bytes:
    try:
        return json.dumps(value, sort_keys=True, ensure_ascii=False,
                          separators=(",", ":"), allow_nan=False).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ResearchAgencyError("research workspace accepts finite JSON data only") from exc


@dataclass(frozen=True)
class Revision:
    number: int
    author: str
    reason: str
    at_ms: int
    state: dict[str, Any]


@dataclass(frozen=True)
class ResearchOperation:
    object_id: str
    value: Any
    actor: str
    clock: int


class ResearchWorkspace:
    """Local-first, revisioned research workspace with explicit review provenance."""

    def __init__(self, initial: Mapping[str, Any] | None = None) -> None:
        self._state = copy.deepcopy(dict(initial or {}))
        _dump(self._state)
        self._revisions = [Revision(0, "system", "initial", 0, copy.deepcopy(self._state))]
        self._preview: dict[str, tuple[int, dict[str, Any]]] = {}
        self._shared: dict[str, ResearchOperation] = {}
        self._privacy: list[dict[str, Any]] = []
        self._context: dict[str, dict[str, Any]] = {}
        self._attention: dict[str, int] = {}

    @property
    def revision(self) -> int:
        return self._revisions[-1].number

    @property
    def state(self) -> dict[str, Any]:
        return copy.deepcopy(self._state)

    def commit(self, changes: Mapping[str, Any], *, author: str, reason: str,
               at_ms: int, expected_revision: int | None = None) -> int:
        self._expect(expected_revision)
        if not author or not reason or at_ms < 0:
            raise ResearchAgencyError("author, reason and non-negative time are required")
        candidate = copy.deepcopy(self._state)
        candidate.update(copy.deepcopy(dict(changes)))
        _dump(candidate)
        return self._append(candidate, author, reason, at_ms)

    def preview(self, changes: Mapping[str, Any], *, expected_revision: int | None = None) -> str:
        self._expect(expected_revision)
        candidate = copy.deepcopy(self._state)
        candidate.update(copy.deepcopy(dict(changes)))
        _dump(candidate)
        token = hashlib.sha256(_dump([self.revision, candidate, len(self._preview)])).hexdigest()
        self._preview[token] = (self.revision, candidate)
        return token

    def apply_preview(self, token: str, *, author: str, at_ms: int) -> int:
        item = self._preview.pop(token, None)
        if item is None:
            raise ResearchAgencyError("preview is unknown or already consumed")
        base, candidate = item
        self._expect(base)
        return self._append(candidate, author, "apply research what-if", at_ms)

    def undo_to(self, revision: int, *, author: str, at_ms: int) -> int:
        target = next((item.state for item in self._revisions if item.number == revision), None)
        if target is None:
            raise ResearchAgencyError("revision is not in local history")
        return self._append(copy.deepcopy(target), author, f"restore revision {revision}", at_ms)

    def timeline(self) -> list[dict[str, Any]]:
        return [{"revision": row.number, "author": row.author, "reason": row.reason,
                 "at_ms": row.at_ms} for row in self._revisions]

    def export_open(self) -> str:
        body = {
            "schema": SCHEMA, "revision": self.revision, "state": self._state,
            "history": [{"revision": r.number, "author": r.author, "reason": r.reason,
                         "at_ms": r.at_ms, "state": r.state} for r in self._revisions],
            "shared": {k: {"object_id": v.object_id, "value": v.value,
                           "actor": v.actor, "clock": v.clock}
                       for k, v in sorted(self._shared.items())},
        }
        return json.dumps({"body": body, "sha256": hashlib.sha256(_dump(body)).hexdigest()},
                          ensure_ascii=False, sort_keys=True, separators=(",", ":"))

    @classmethod
    def import_open(cls, source: str) -> "ResearchWorkspace":
        try:
            envelope = json.loads(source)
            body = envelope["body"]
        except (ValueError, TypeError, KeyError) as exc:
            raise ResearchAgencyError("invalid open research export") from exc
        if body.get("schema") != SCHEMA or hashlib.sha256(_dump(body)).hexdigest() != envelope.get("sha256"):
            raise ResearchAgencyError("schema or integrity check failed")
        workspace = cls(body["state"])
        history = body["history"]
        if not history or history[-1]["state"] != body["state"] or history[-1]["revision"] != body["revision"]:
            raise ResearchAgencyError("history does not describe exported state")
        workspace._revisions = [Revision(int(row["revision"]), str(row["author"]),
                                          str(row["reason"]), int(row["at_ms"]),
                                          copy.deepcopy(row["state"])) for row in history]
        if any(a.number >= b.number for a, b in zip(workspace._revisions, workspace._revisions[1:])):
            raise ResearchAgencyError("history revisions must increase")
        workspace._state = copy.deepcopy(body["state"])
        workspace._shared = {k: ResearchOperation(v["object_id"], v["value"], v["actor"], int(v["clock"]))
                              for k, v in body.get("shared", {}).items()}
        return workspace

    def merge_operations(self, operations: Iterable[ResearchOperation]) -> dict[str, Any]:
        for operation in operations:
            if not operation.object_id or not operation.actor or operation.clock < 0:
                raise ResearchAgencyError("shared research operations require an author and logical clock")
            _dump(operation.value)
            old = self._shared.get(operation.object_id)
            if old is None or (operation.clock, operation.actor) > (old.clock, old.actor):
                self._shared[operation.object_id] = operation
        return {key: copy.deepcopy(value.value) for key, value in sorted(self._shared.items())}

    @staticmethod
    def explain_claim(status: str, evidence: Iterable[Mapping[str, Any]]) -> dict[str, Any]:
        rows = []
        for row in evidence:
            source = row.get("source_id")
            contribution = row.get("contribution")
            if not isinstance(source, str) or not source or not isinstance(contribution, (int, float)):
                raise ResearchAgencyError("each explanation needs a source_id and numeric contribution")
            rows.append({"source_id": source, "contribution": float(contribution),
                         "role": row.get("role", "supporting")})
        rows.sort(key=lambda item: (-abs(item["contribution"]), item["source_id"]))
        return {"status": status, "evidence": rows,
                "strongest_source": rows[0]["source_id"] if rows else None,
                "warning": "finite computation is not a proof" if status != "proved" else None}

    def privacy_receipt(self, *, subject: str, data_class: str, purpose: str,
                        destination: str, at_ms: int) -> None:
        if not all((subject, data_class, purpose, destination)) or at_ms < 0:
            raise ResearchAgencyError("privacy receipt is incomplete")
        self._privacy.append({"subject": subject, "data_class": data_class,
                              "purpose": purpose, "destination": destination, "at_ms": at_ms})

    def privacy_report(self, subject: str) -> list[dict[str, Any]]:
        return [dict(item) for item in self._privacy if item["subject"] == subject]

    def forget_subject(self, subject: str) -> int:
        before = len(self._privacy)
        self._privacy = [item for item in self._privacy if item["subject"] != subject]
        self._context = {key: item for key, item in self._context.items()
                         if item["subject"] != subject}
        return before - len(self._privacy)

    def remember_context(self, key: str, value: Any, *, subject: str,
                         scope: str, expires_ms: int) -> None:
        if not key or not subject or not scope or expires_ms < 0:
            raise ResearchAgencyError("context requires identity, scope and expiry")
        _dump(value)
        self._context[key] = {"value": copy.deepcopy(value), "subject": subject,
                              "scope": scope, "expires_ms": expires_ms}

    def recall_context(self, key: str, *, scope: str, now_ms: int) -> Any:
        item = self._context.get(key)
        if item is None or item["scope"] != scope or now_ms > item["expires_ms"]:
            return None
        return copy.deepcopy(item["value"])

    def admit_review_notice(self, notice_id: str, day_key: str, daily_budget: int,
                            *, urgent: bool = False) -> str:
        if not notice_id or not day_key or daily_budget < 0:
            raise ResearchAgencyError("notice, day and non-negative budget are required")
        if urgent:
            return "deliver"
        used = self._attention.get(day_key, 0)
        if used >= daily_budget:
            return "defer"
        self._attention[day_key] = used + 1
        return "deliver"

    @staticmethod
    def validate_extension(manifest: Mapping[str, Any], granted: set[str]) -> tuple[str, ...]:
        actions = manifest.get("actions")
        caps = set(manifest.get("capabilities", []))
        if manifest.get("schema") != "kaskad.research-extension.v1":
            raise ResearchAgencyError("unknown research extension schema")
        if not isinstance(actions, list) or len(actions) > 24 or not caps.issubset(granted):
            raise ResearchAgencyError("extension exceeds its step or capability budget")
        allowed = {"read_claim", "compare_evidence", "append_citation", "run_finite_check"}
        if any(name not in allowed for name in actions):
            raise ResearchAgencyError("extension requested an unsupported research operation")
        return tuple(actions)

    def _expect(self, expected: int | None) -> None:
        if expected is not None and expected != self.revision:
            raise ResearchAgencyError("stale research revision")

    def _append(self, state: dict[str, Any], author: str, reason: str, at_ms: int) -> int:
        if not author or at_ms < 0:
            raise ResearchAgencyError("author and non-negative time are required")
        _dump(state)
        number = self.revision + 1
        self._state = copy.deepcopy(state)
        self._revisions.append(Revision(number, author, reason, at_ms, copy.deepcopy(state)))
        return number
