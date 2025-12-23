#!/usr/bin/env python3
"""Mechanical QA checks before LLM verification.

Catches obvious issues quickly and cheaply:
- JSON validity
- Required fields present
- Character name consistency
- Empty/too-short entries
- Duplicate detection

Usage:
    python 04_mechanical_qa.py                    # Check all extracted files
    python 04_mechanical_qa.py --file dialogue_ch01.jsonl  # Check specific file
"""

import argparse
import json
import re
from collections import Counter
from pathlib import Path

EXTRACTED_DIR = Path("data/extracted")
QA_DIR = Path("data/qa")

# Valid character names (add more as needed)
VALID_CHARACTERS = {
    "Pooh", "Piglet", "Eeyore", "Rabbit", "Owl", 
    "Kanga", "Roo", "Tigger", "Christopher Robin", "Narrator",
    "Unknown"  # Allowed for ambiguous cases
}

# Common misspellings/variations to flag
CHARACTER_ALIASES = {
    "winnie-the-pooh": "Pooh",
    "winnie the pooh": "Pooh",
    "winnie": "Pooh",
    "the bear": "Pooh",
    "edward bear": "Pooh",
    "christopher": "Christopher Robin",
    "the boy": "Christopher Robin",
    "cr": "Christopher Robin",
}


def check_json_validity(filepath: Path) -> list[dict]:
    """Check each line is valid JSON. Returns list of issues."""
    issues = []
    valid_entries = []
    
    with open(filepath) as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            try:
                entry = json.loads(line)
                entry["_line_num"] = line_num
                valid_entries.append(entry)
            except json.JSONDecodeError as e:
                issues.append({
                    "line": line_num,
                    "issue": "invalid_json",
                    "detail": str(e),
                    "severity": "error"
                })
    
    return issues, valid_entries


def check_required_fields(entries: list[dict], file_type: str) -> list[dict]:
    """Check required fields are present based on file type."""
    issues = []
    
    required = {
        "dialogue": ["character", "dialogue", "context"],
        # "characters": ["character", "passage", "type", "reveals"],  # TODO: schema unclear
        "narrative": ["passage", "technique", "voice"],
    }
    
    # Detect file type from filename
    # Skip characters files - schema unclear
    if file_type == "characters":
        return issues
    fields = required.get(file_type, required["dialogue"])
    
    for entry in entries:
        line_num = entry.get("_line_num", "?")
        missing = [f for f in fields if f not in entry or not entry[f]]
        if missing:
            issues.append({
                "line": line_num,
                "issue": "missing_fields",
                "detail": f"Missing: {', '.join(missing)}",
                "severity": "error"
            })
    
    return issues


def check_character_names(entries: list[dict]) -> list[dict]:
    """Check character names are valid and consistent."""
    issues = []
    
    for entry in entries:
        if "character" not in entry:
            continue
            
        line_num = entry.get("_line_num", "?")
        char = entry["character"]
        char_lower = char.lower()
        
        # Check for aliases that should be normalized
        if char_lower in CHARACTER_ALIASES:
            issues.append({
                "line": line_num,
                "issue": "character_alias",
                "detail": f"'{char}' should be '{CHARACTER_ALIASES[char_lower]}'",
                "severity": "warning",
                "auto_fix": CHARACTER_ALIASES[char_lower]
            })
        # Check for unknown characters
        elif char not in VALID_CHARACTERS:
            issues.append({
                "line": line_num,
                "issue": "unknown_character",
                "detail": f"Unknown character: '{char}'",
                "severity": "warning"
            })
    
    return issues


def check_content_quality(entries: list[dict]) -> list[dict]:
    """Check for empty, too short, or suspicious content."""
    issues = []
    
    for entry in entries:
        line_num = entry.get("_line_num", "?")
        
        # Check dialogue/passage length
        content = entry.get("dialogue") or entry.get("passage") or ""
        if len(content) < 5:
            issues.append({
                "line": line_num,
                "issue": "too_short",
                "detail": f"Content too short: '{content}'",
                "severity": "warning"
            })
        
        # Check for placeholder text
        placeholders = ["...", "xxx", "TODO", "[dialogue]", "[passage]"]
        if any(p in content.lower() for p in placeholders):
            issues.append({
                "line": line_num,
                "issue": "placeholder_text",
                "detail": "Possible placeholder text detected",
                "severity": "warning"
            })
    
    return issues


def check_duplicates(entries: list[dict]) -> list[dict]:
    """Check for duplicate entries."""
    issues = []
    seen = {}
    
    for entry in entries:
        line_num = entry.get("_line_num", "?")
        content = entry.get("dialogue") or entry.get("passage") or ""
        
        # Normalize for comparison
        normalized = re.sub(r'\s+', ' ', content.lower().strip())
        
        if normalized in seen:
            issues.append({
                "line": line_num,
                "issue": "duplicate",
                "detail": f"Duplicate of line {seen[normalized]}",
                "severity": "warning"
            })
        else:
            seen[normalized] = line_num
    
    return issues


def detect_file_type(filepath: Path) -> str:
    """Detect extraction type from filename."""
    name = filepath.stem.lower()
    if "dialogue" in name:
        return "dialogue"
    elif "character" in name:
        return "characters"
    elif "narrative" in name:
        return "narrative"
    return "dialogue"  # default


def run_qa(filepath: Path) -> dict:
    """Run all mechanical QA checks on a file."""
    file_type = detect_file_type(filepath)

    # Check JSON validity first
    json_issues, valid_entries = check_json_validity(filepath)

    if not valid_entries:
        return {
            "file": filepath.name,
            "type": file_type,
            "total_lines": 0,
            "valid_entries": 0,
            "issue_counts": {"invalid_json": len(json_issues)},
            "summary": {"error": len(json_issues), "warning": 0}
        }

    # Run remaining checks on valid entries
    all_issues = json_issues
    all_issues.extend(check_required_fields(valid_entries, file_type))
    all_issues.extend(check_character_names(valid_entries))
    all_issues.extend(check_content_quality(valid_entries))
    all_issues.extend(check_duplicates(valid_entries))

    # Summarize by severity and issue type
    severity_counts = Counter(i["severity"] for i in all_issues)
    issue_type_counts = Counter(i["issue"] for i in all_issues)

    return {
        "file": filepath.name,
        "type": file_type,
        "total_lines": len(valid_entries) + len(json_issues),
        "valid_entries": len(valid_entries),
        "issue_counts": dict(issue_type_counts),
        "summary": dict(severity_counts)
    }


def save_qa_report(results: list[dict]):
    """Save QA results to file."""
    QA_DIR.mkdir(parents=True, exist_ok=True)
    
    report_path = QA_DIR / "mechanical_qa_report.json"
    with open(report_path, "w") as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Full report saved to {report_path}")


def main():
    parser = argparse.ArgumentParser(description="Run mechanical QA checks")
    parser.add_argument("--file", help="Check specific file only")
    args = parser.parse_args()
    
    if args.file:
        files = [EXTRACTED_DIR / args.file]
    else:
        files = list(EXTRACTED_DIR.glob("*.jsonl"))
        # Exclude merged files
        files = [f for f in files if not f.name.startswith("all_")]
    
    if not files:
        print(f"No files found in {EXTRACTED_DIR}/")
        return
    
    print("🔍 Running mechanical QA checks...\n")
    
    results = []
    total_issues = {"error": 0, "warning": 0}
    
    for filepath in sorted(files):
        result = run_qa(filepath)
        results.append(result)
        
        # Print summary for this file
        errors = result["summary"].get("error", 0)
        warnings = result["summary"].get("warning", 0)
        total_issues["error"] += errors
        total_issues["warning"] += warnings
        
        status = "✓" if errors == 0 else "✗"
        print(f"{status} {result['file']}: {result['valid_entries']} entries, {errors} errors, {warnings} warnings")

        # Show issue type breakdown if any
        if result["issue_counts"]:
            counts = ", ".join(f"{k}:{v}" for k, v in result["issue_counts"].items())
            print(f"   └─ {counts}")
    
    # Overall summary
    print(f"\n{'─' * 40}")
    print(f"Total: {total_issues['error']} errors, {total_issues['warning']} warnings")
    
    if total_issues["error"] > 0:
        print("\n⚠️  Errors found! Fix before proceeding to LLM QA.")
    else:
        print("\n✓ Mechanical checks passed. Ready for LLM QA sampling.")
    
    save_qa_report(results)


if __name__ == "__main__":
    main()
