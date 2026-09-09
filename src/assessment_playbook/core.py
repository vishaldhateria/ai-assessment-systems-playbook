from __future__ import annotations

import hashlib
from typing import Any


def evaluate_assessment(events: dict[str, Any]) -> dict[str, Any]:
    score = sum(int(item["score"]) for item in events["submissions"])
    maximum = int(events["rubric"]["maximum_score"])
    risks = events.get("proctoring_events", [])
    return {
        "assessment_id": events["assessment_id"],
        "candidate_id": events["candidate_id"],
        "score": score,
        "maximum_score": maximum,
        "outcome": ("pass" if score >= int(events["rubric"]["pass_score"]) else "not_yet_pass"),
        "evidence": [item["evidence"] for item in events["submissions"]],
        "proctoring": {
            "decision": "review" if risks else "clear",
            "automatic_failure": False,
            "risk_events": risks,
        },
    }


def submit_appeal(candidate_id: str, reason: str, submitted_at: str) -> dict[str, Any]:
    material = f"{candidate_id}|{reason}|{submitted_at}".encode()
    receipt = hashlib.sha256(material).hexdigest()[:16]
    return {
        "receipt_id": receipt,
        "candidate_id": candidate_id,
        "reason": reason,
        "submitted_at": submitted_at,
        "status": "pending_independent_review",
    }
