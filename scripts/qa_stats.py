#!/usr/bin/env python3
"""Parse QA logs and report statistics."""

import json
from pathlib import Path
from collections import Counter

def parse_qa_logs(qa_dir: Path):
    stats = {}

    for qa_file in sorted(qa_dir.glob("qa_*.jsonl")):
        file_stats = {
            "total": 0,
            "verified": 0,
            "flagged": 0,
            "disputed": 0,
            "issues": Counter()
        }

        with open(qa_file) as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    entry = json.loads(line)
                    file_stats["total"] += 1
                    status = entry.get("status", "unknown")
                    if status in file_stats:
                        file_stats[status] += 1
                    if "issue" in entry:
                        file_stats["issues"][entry["issue"]] += 1
                except json.JSONDecodeError:
                    pass

        stats[qa_file.name] = file_stats

    return stats

def print_report(stats: dict):
    print("=" * 70)
    print("QA STATS REPORT")
    print("=" * 70)

    totals = {"total": 0, "verified": 0, "flagged": 0, "disputed": 0}
    all_issues = Counter()

    for filename, file_stats in stats.items():
        total = file_stats["total"]
        if total == 0:
            continue

        verified = file_stats["verified"]
        flagged = file_stats["flagged"]
        disputed = file_stats["disputed"]
        pct = (verified / total * 100) if total else 0

        print(f"\n{filename}")
        print(f"  Total: {total}  Verified: {verified} ({pct:.0f}%)  Flagged: {flagged}  Disputed: {disputed}")

        if file_stats["issues"]:
            print("  Issues:")
            for issue, count in file_stats["issues"].most_common(5):
                print(f"    - {issue}: {count}")

        totals["total"] += total
        totals["verified"] += verified
        totals["flagged"] += flagged
        totals["disputed"] += disputed
        all_issues.update(file_stats["issues"])

    print("\n" + "=" * 70)
    print("SUMMARY")
    print("=" * 70)
    pct = (totals["verified"] / totals["total"] * 100) if totals["total"] else 0
    print(f"Total entries checked: {totals['total']}")
    print(f"  Verified: {totals['verified']} ({pct:.0f}%)")
    print(f"  Flagged:  {totals['flagged']}")
    print(f"  Disputed: {totals['disputed']}")

    if all_issues:
        print("\nTop issues across all files:")
        for issue, count in all_issues.most_common(10):
            print(f"  - {issue}: {count}")

if __name__ == "__main__":
    qa_dir = Path(__file__).parent.parent / "data" / "qa"
    if not qa_dir.exists():
        print(f"QA directory not found: {qa_dir}")
        exit(1)

    stats = parse_qa_logs(qa_dir)
    print_report(stats)
