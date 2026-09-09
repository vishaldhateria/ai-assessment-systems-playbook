from __future__ import annotations

import argparse
import json
from pathlib import Path

from .core import evaluate_assessment


def main() -> int:
    parser = argparse.ArgumentParser(description="Evaluate synthetic assessment events")
    parser.add_argument("events", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    events = json.loads(args.events.read_text(encoding="utf-8"))
    report = evaluate_assessment(events)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    status = f"{report['outcome']}/{report['proctoring']['decision']}"
    print(f"{status}: {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
