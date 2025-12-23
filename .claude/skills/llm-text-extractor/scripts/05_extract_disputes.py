#!/usr/bin/env python3
"""
Extract disputed entries from QA reports for judge review.

Reads all QA files, filters for disputed entries, and creates
consolidated dispute files ready for the extraction-judge agent.
"""

import json
import sys
from pathlib import Path
from collections import defaultdict


def find_source_file(qa_filename: str, chapters_dir: Path) -> Path | None:
    """Map QA filename back to source chapter file."""
    # qa_dialogue_winnie_the_pooh_ch01.jsonl -> winnie_the_pooh_ch01.txt
    # qa_characters_house_at_pooh_corner_ch07.jsonl -> house_at_pooh_corner_ch07.txt

    name = qa_filename.replace("qa_", "")
    # Remove type prefix (dialogue_, characters_, narrative_)
    for prefix in ["dialogue_", "characters_", "narrative_"]:
        if name.startswith(prefix):
            name = name[len(prefix):]
            break

    name = name.replace(".jsonl", ".txt")
    source_path = chapters_dir / name

    if source_path.exists():
        return source_path
    return None


def find_extracted_file(qa_filename: str, extracted_dir: Path) -> Path | None:
    """Map QA filename back to extracted file."""
    # qa_dialogue_winnie_the_pooh_ch01.jsonl -> dialogue_winnie_the_pooh_ch01.jsonl
    name = qa_filename.replace("qa_", "")
    extracted_path = extracted_dir / name

    if extracted_path.exists():
        return extracted_path
    return None


def get_original_entry(extracted_path: Path, entry_index: int) -> dict | None:
    """Get the original entry from the extracted file."""
    try:
        with open(extracted_path) as f:
            for i, line in enumerate(f):
                if i == entry_index:
                    return json.loads(line)
    except Exception:
        pass
    return None


def main():
    base_dir = Path(__file__).parent.parent.parent.parent.parent
    qa_dir = base_dir / "data" / "qa"
    chapters_dir = base_dir / "data" / "chapters"
    extracted_dir = base_dir / "data" / "extracted"
    disputes_dir = qa_dir / "disputes"

    if not qa_dir.exists():
        print("No QA directory found")
        sys.exit(1)

    disputes_dir.mkdir(exist_ok=True)

    # Collect all disputes
    all_disputes = []
    files_with_disputes = defaultdict(list)

    for qa_file in qa_dir.glob("qa_*.jsonl"):
        source_path = find_source_file(qa_file.name, chapters_dir)
        extracted_path = find_extracted_file(qa_file.name, extracted_dir)

        with open(qa_file) as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue

                # Include both disputed and flagged entries
                if entry.get("status") in ("disputed", "flagged"):
                    dispute = {
                        "qa_file": str(qa_file),
                        "source_file": str(source_path) if source_path else None,
                        "extracted_file": str(extracted_path) if extracted_path else None,
                        "entry_index": entry.get("entry_index"),
                        "status": entry.get("status"),
                        "issue": entry.get("issue"),
                        "qa_entry": entry,
                    }

                    # Add original entry if available
                    if extracted_path:
                        original = get_original_entry(extracted_path, entry.get("entry_index", -1))
                        if original:
                            dispute["original_entry"] = original

                    all_disputes.append(dispute)
                    files_with_disputes[qa_file.name].append(dispute)

    if not all_disputes:
        print("No disputed or flagged entries found!")
        return

    # Write consolidated disputes file
    consolidated_path = disputes_dir / "all_disputes.jsonl"
    with open(consolidated_path, "w") as f:
        for dispute in all_disputes:
            f.write(json.dumps(dispute) + "\n")

    # Write per-file dispute summaries
    for qa_filename, disputes in files_with_disputes.items():
        summary_path = disputes_dir / f"disputes_{qa_filename}"
        with open(summary_path, "w") as f:
            for dispute in disputes:
                f.write(json.dumps(dispute) + "\n")

    # Print summary
    print(f"Found {len(all_disputes)} disputed/flagged entries")
    print()
    print("By status:")
    by_status = defaultdict(int)
    for d in all_disputes:
        by_status[d["status"]] += 1
    for status, count in sorted(by_status.items()):
        print(f"  {status}: {count}")

    print()
    print("By file:")
    for qa_filename, disputes in sorted(files_with_disputes.items()):
        print(f"  {qa_filename}: {len(disputes)}")

    print()
    print(f"Output written to: {disputes_dir}")
    print()
    print("To invoke judge on all disputes:")
    print(f"  @extraction-judge disputes={consolidated_path}")


if __name__ == "__main__":
    main()
