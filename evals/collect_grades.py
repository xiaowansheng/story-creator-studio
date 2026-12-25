#!/usr/bin/env python3
"""Collect grading.json files from an eval iteration and print a Markdown table.

Usage: python3 evals/collect_grades.py evals/iteration-1
"""
from __future__ import annotations

import json
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__.strip())
        return 2
    base = Path(argv[1])
    if not base.is_dir():
        print(f"ERROR: not a directory: {base}", file=sys.stderr)
        return 1
    rows = []
    total_assertions = 0
    passed_assertions = 0
    for path in sorted(base.glob("*/grading.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        assertions = data.get("assertions", [])
        passed = sum(1 for a in assertions if a.get("passed") is True)
        total_assertions += len(assertions)
        passed_assertions += passed
        rows.append((data.get("eval_id", path.parent.name), data.get("verdict", "?"), passed, len(assertions), data.get("eval_name", path.parent.name)))
    print(f"| ID | 场景 | 结果 | 断言通过 |")
    print(f"|---|---|---|---|")
    for eid, verdict, passed, total, name in rows:
        print(f"| {eid} | {name} | {verdict} | {passed}/{total} |")
    print()
    print(f"Cases graded: {len(rows)}; assertions passed: {passed_assertions}/{total_assertions}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
