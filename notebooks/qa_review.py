import marimo

__generated_with = "0.18.4"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo
    import json
    from pathlib import Path
    from collections import Counter
    return Counter, Path, json, mo


@app.cell
def _(Path, json):
    # Load all QA files
    qa_dir = Path("data/qa")
    chapters_dir = Path("data/chapters")  # Source texts are here
    extracted_dir = Path("data/extracted")

    def load_qa_files():
        qa_data = []
        for qa_file in sorted(qa_dir.glob("qa_*.jsonl")):
            file_type = qa_file.stem.replace("qa_", "").split("_")[0]  # dialogue/narrative/characters
            with open(qa_file) as f:
                for line_num, line in enumerate(f, 1):
                    line = line.strip()
                    if not line:
                        continue
                    try:
                        entry = json.loads(line)
                        entry["_qa_file"] = qa_file.name
                        entry["_type"] = file_type
                        entry["_line"] = line_num
                        qa_data.append(entry)
                    except json.JSONDecodeError:
                        pass
        return qa_data

    qa_data = load_qa_files()
    f"Loaded {len(qa_data)} QA entries"
    return (qa_data,)


@app.cell
def _(mo, qa_data):
    # Filters
    status_filter = mo.ui.dropdown(
        options=["all", "verified", "flagged", "disputed"],
        value="flagged",
        label="Status"
    )
    type_filter = mo.ui.dropdown(
        options=["all", "dialogue", "narrative", "characters"],
        value="all",
        label="Type"
    )
    # Collect unique issues from data
    unique_issues = sorted(set(e.get("issue") for e in qa_data if e.get("issue")))
    issue_filter = mo.ui.dropdown(
        options=["all"] + unique_issues,
        value="all",
        label="Issue"
    )
    mo.hstack([status_filter, type_filter, issue_filter])
    return issue_filter, status_filter, type_filter


@app.cell
def _(issue_filter, qa_data, status_filter, type_filter):
    # Filter data
    filtered = qa_data
    if status_filter.value != "all":
        filtered = [e for e in filtered if e.get("status") == status_filter.value]
    if type_filter.value != "all":
        filtered = [e for e in filtered if e.get("_type") == type_filter.value]
    if issue_filter.value != "all":
        filtered = [e for e in filtered if e.get("issue") == issue_filter.value]

    filtered_summary = f"Showing {len(filtered)} entries"
    filtered_summary
    return (filtered,)


@app.cell
def _(filtered, mo):
    # Entry selector
    if not filtered:
        entry_selector = mo.md("No entries match filter")
        selected_idx = None
    else:
        options = {
            f"{e['_qa_file']}:{e['_line']} [{e.get('status', '?')}] {e.get('character', e.get('passage', '')[:30] if 'passage' in e else '')[:40]}": i
            for i, e in enumerate(filtered)
        }
        entry_selector = mo.ui.dropdown(
            options=options,
            label="Select entry"
        )
    entry_selector
    return (entry_selector,)


@app.cell
def _(entry_selector, filtered, json, mo):
    # Show selected entry
    if hasattr(entry_selector, 'value') and entry_selector.value is not None:
        entry = filtered[entry_selector.value]
        entry_display = mo.md(f"""
    ### Entry Details
    ```json
    {json.dumps(entry, indent=2)}
    ```
    """)
    else:
        entry_display = mo.md("Select an entry above")
        entry = None
    entry_display
    return (entry,)


@app.cell
def _(Path, entry, json, mo):
    # Show the original extracted entry (from the extraction file, not QA)
    def get_extracted_entry(qa_filename, entry_index):
        extracted_filename = qa_filename.replace("qa_", "")
        extracted_path = Path("data/extracted") / extracted_filename
        if not extracted_path.exists():
            return None, f"Extracted file not found: {extracted_path}"
        with open(extracted_path) as fh:
            for idx, raw_line in enumerate(fh):
                if idx == entry_index:
                    try:
                        return json.loads(raw_line.strip()), extracted_filename
                    except json.JSONDecodeError:
                        return {"error": "Failed to parse JSON", "raw": raw_line.strip()}, extracted_filename
        return None, f"Entry index {entry_index} not found in {extracted_filename}"

    if entry and "entry_index" in entry:
        extracted_entry, info = get_extracted_entry(entry["_qa_file"], entry["entry_index"])
        if extracted_entry:
            extracted_display = mo.md(f"""
    ### Original Extracted Entry (line {entry['entry_index']} in {info})
    ```json
    {json.dumps(extracted_entry, indent=2)}
    ```
    """)
        else:
            extracted_display = mo.md(info)
    else:
        extracted_display = mo.md("")

    extracted_display
    return


@app.cell
def _(Path, entry, mo):
    # Find and show source text
    def get_source_file(qa_filename):
        # qa_dialogue_winnie_the_pooh_ch01.jsonl -> winnie_the_pooh_ch01
        parts = qa_filename.replace("qa_", "").replace(".jsonl", "")
        # Remove type prefix (dialogue_, narrative_, characters_)
        for prefix in ["dialogue_", "narrative_", "characters_"]:
            if parts.startswith(prefix):
                parts = parts[len(prefix):]
                break
        return parts + ".txt"

    if entry:
        source_name = get_source_file(entry["_qa_file"])
        source_path = Path("data/chapters") / source_name
        if source_path.exists():
            source_text = source_path.read_text()
        else:
            source_text = f"Source file not found: {source_path}"
    else:
        source_text = ""
        source_name = ""

    search_input = mo.ui.text(
        placeholder="Search in source...",
        value=entry.get("dialogue", entry.get("passage", ""))[:50] if entry else "",
        label="Search",
        full_width=True
    )
    search_input
    return search_input, source_name, source_text


@app.cell
def _(mo, search_input, source_name, source_text):
    # Display source with search highlighting
    import re

    def highlight_search(text, query):
        if not query or len(query) < 3:
            return text
        try:
            pattern = re.escape(query)
            highlighted = re.sub(
                f"({pattern})",
                r"**\1**",
                text,
                flags=re.IGNORECASE
            )
            return highlighted
        except:
            return text

    if source_text and search_input.value:
        # Find matches and show context
        query = search_input.value
        lines = source_text.split("\n")
        matches = []
        for i, line in enumerate(lines):
            if query.lower() in line.lower():
                start = max(0, i - 2)
                end = min(len(lines), i + 3)
                context = "\n".join(lines[start:end])
                matches.append((i + 1, context))

        if matches:
            match_display = f"### Found {len(matches)} match(es) in {source_name}\n\n"
            for line_num, context in matches[:5]:  # Show first 5
                match_display += f"**Line {line_num}:**\n```\n{context}\n```\n\n"
        else:
            match_display = f"No matches for '{query}' in {source_name}"

        source_display = mo.md(match_display)
    elif source_text:
        source_display = mo.md(f"### Source: {source_name}\nEnter search term above to find text")
    else:
        source_display = mo.md("No source loaded")

    source_display
    return


@app.cell
def _(Counter, mo, qa_data):
    # Stats summary
    status_counts = Counter(e.get("status") for e in qa_data)
    type_counts = Counter(e.get("_type") for e in qa_data)
    issue_counts = Counter(e.get("issue") for e in qa_data if e.get("issue"))

    stats_md = f"""
    ### QA Summary
    | Status | Count |
    |--------|-------|
    | Verified | {status_counts.get('verified', 0)} |
    | Flagged | {status_counts.get('flagged', 0)} |
    | Disputed | {status_counts.get('disputed', 0)} |

    ### By Type
    | Type | Count |
    |------|-------|
    | Dialogue | {type_counts.get('dialogue', 0)} |
    | Narrative | {type_counts.get('narrative', 0)} |
    | Characters | {type_counts.get('characters', 0)} |

    ### Top Issues
    """
    for issue, count in issue_counts.most_common(5):
        stats_md += f"- {issue}: {count}\n"

    mo.md(stats_md)
    return


if __name__ == "__main__":
    app.run()
