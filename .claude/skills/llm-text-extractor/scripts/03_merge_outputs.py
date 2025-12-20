#!/usr/bin/env python3
"""Merge extracted JSONL files into combined outputs."""

import json
from pathlib import Path

EXTRACTED_DIR = Path("data/extracted")


def merge_jsonl_files(pattern: str, output_name: str) -> int:
    """Merge all files matching pattern into single output file."""
    files = sorted(EXTRACTED_DIR.glob(pattern))

    if not files:
        return 0

    output_path = EXTRACTED_DIR / output_name
    count = 0
    errors = 0

    with open(output_path, "w", encoding="utf-8") as out:
        for file_path in files:
            with open(file_path, "r", encoding="utf-8") as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        json.loads(line)  # Validate JSON
                        out.write(line + "\n")
                        count += 1
                    except json.JSONDecodeError:
                        errors += 1
                        if errors <= 3:  # Only show first few errors
                            print(f"  ⚠ Invalid JSON in {file_path.name}:{line_num}")

    print(f"  ✓ {output_name}: {count} entries from {len(files)} files")
    if errors:
        print(f"    ({errors} invalid lines skipped)")

    return count


def main():
    if not EXTRACTED_DIR.exists():
        print(f"No extracted data in {EXTRACTED_DIR}/")
        print("Run the extraction tasks first!")
        return

    print("Merging extracted files...\n")

    merges = [
        ("dialogue_*.jsonl", "all_dialogue.jsonl"),
        ("characters_*.jsonl", "all_characters.jsonl"),
        ("narrative_*.jsonl", "all_narrative.jsonl"),
        ("situations_*.jsonl", "all_situations.jsonl"),
    ]

    total = 0
    for pattern, output in merges:
        total += merge_jsonl_files(pattern, output)

    print(f"\n✓ Total: {total} entries merged")

    # Summary
    print("\n--- Final Files ---")
    for f in sorted(EXTRACTED_DIR.glob("all_*.jsonl")):
        count = sum(1 for _ in open(f))
        size_kb = f.stat().st_size / 1024
        print(f"  {f.name}: {count} entries ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
