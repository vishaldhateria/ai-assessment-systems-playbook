# AI Assessment Systems Playbook

> **NOT APPROVED FOR PUBLIC RELEASE** — private review artifact using fictional organizations and synthetic data only.

An accountable assessment reference system with rubric grading, proctoring-risk triage, appeals, and deterministic audit receipts over synthetic events.

## Quick start

```bash
uv sync --extra dev
uv run pytest -q
uv run ruff check .
uv run mypy
uv run assessment-playbook examples/assessment_events.json --output output/report.json
uv run python scripts/scan_secrets.py
```

The CLI is deterministic and offline. Generated evidence is written to `output/`, which is ignored. See `docs/architecture.md`, `docs/data-contract.md`, and `docs/testing.md`.

## Boundaries

This is an implemented reference toolkit, not a claim about production deployments or outcomes. It does not replace accountable human approval. All examples are intentionally synthetic.
