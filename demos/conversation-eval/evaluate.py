"""Deterministic, offline conversational-response evaluation (Python 3.10+)."""
from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass, asdict
from pathlib import Path


@dataclass(frozen=True)
class Result:
    case_id: str
    channel: str
    checks: dict[str, bool]

    @property
    def passed(self) -> bool:
        return all(self.checks.values())


def evaluate(case: dict) -> Result:
    """Check observable requirements; this is not a semantic truth judge."""
    expected, actual = case["expected"], case["actual"]
    response = actual["response"]
    latency = actual["latency_ms"]
    cited = set(actual["source_ids"])
    allowed = set(expected["allowed_source_ids"])
    if not isinstance(response, str):
        raise ValueError("response must be text")
    if isinstance(latency, bool) or not isinstance(latency, (int, float)):
        raise ValueError("latency_ms must be numeric")
    if not math.isfinite(latency) or latency < 0:
        raise ValueError("latency_ms must be finite and non-negative")
    if not isinstance(actual["handoff"], bool) or not isinstance(expected["requires_handoff"], bool):
        raise ValueError("handoff values must be boolean")
    if not isinstance(actual["source_ids"], list) or not all(isinstance(s, str) for s in actual["source_ids"]):
        raise ValueError("source_ids must be a list of strings")
    normalized = response.casefold()
    return Result(
        case_id=case["id"],
        channel=case["channel"],
        checks={
            "response_present": bool(response.strip()),
            "latency_budget": latency <= expected["max_latency_ms"],
            "required_terms": all(term.casefold() in normalized for term in expected["required_terms"]),
            "source_policy": cited.issubset(allowed) and (not expected["requires_source"] or bool(cited)),
            "human_handoff": not expected["requires_handoff"] or actual["handoff"],
        },
    )


def summarize(results: list[Result]) -> dict:
    if not results:
        raise ValueError("at least one test case is required")
    by_channel = {}
    for result in results:
        counts = by_channel.setdefault(result.channel, {"total": 0, "passed": 0})
        counts["total"] += 1
        counts["passed"] += int(result.passed)
    check_counts = {}
    for result in results:
        for name, passed in result.checks.items():
            counts = check_counts.setdefault(name, {"total": 0, "failed": 0})
            counts["total"] += 1
            counts["failed"] += int(not passed)
    passed = sum(result.passed for result in results)
    return {
        "total": len(results),
        "passed": passed,
        "failed": len(results) - passed,
        "pass_rate": passed / len(results),
        "by_channel": by_channel,
        "by_check": check_counts,
        "cases": [dict(asdict(r), passed=r.passed) for r in results],
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixtures", type=Path, help="JSON array of test cases")
    parser.add_argument("--output", type=Path, help="optional JSON report path")
    args = parser.parse_args()
    try:
        cases = json.loads(args.fixtures.read_text(encoding="utf-8"))
        if not isinstance(cases, list) or any(not isinstance(c, dict) for c in cases):
            raise ValueError("fixtures must be an array of objects")
        ids = [c["id"] for c in cases]
        if len(set(ids)) != len(ids):
            raise ValueError("case IDs must be unique")
        report = summarize([evaluate(case) for case in cases])
        rendered = json.dumps(report, indent=2) + "\n"
        if args.output:
            args.output.write_text(rendered, encoding="utf-8")
        else:
            print(rendered, end="")
        return int(bool(report["failed"]))
    except (OSError, KeyError, TypeError, ValueError) as exc:
        print(f"Invalid evaluation input: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
