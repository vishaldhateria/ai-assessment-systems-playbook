import json
from pathlib import Path

from assessment_playbook.core import evaluate_assessment, submit_appeal


def fixture():
    return json.loads((Path(__file__).parents[1] / "examples/assessment_events.json").read_text())


def test_rubric_grades_synthetic_events():
    result = evaluate_assessment(fixture())
    assert result["score"] == 7
    assert result["maximum_score"] == 10
    assert result["outcome"] == "pass"


def test_risk_events_require_human_review_not_auto_failure():
    result = evaluate_assessment(fixture())
    assert result["proctoring"]["decision"] == "review"
    assert result["proctoring"]["automatic_failure"] is False


def test_appeal_creates_deterministic_audit_receipt():
    first = submit_appeal("candidate-104", "rubric item 2 needs review", "2026-01-15T12:00:00Z")
    second = submit_appeal("candidate-104", "rubric item 2 needs review", "2026-01-15T12:00:00Z")
    assert first == second
    assert first["status"] == "pending_independent_review"
