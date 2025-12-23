import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import json
    import os
    from pathlib import Path
    import pandas as pd
    return Path, json, mo, pd


@app.cell
def _(Path):
    # Scan extracted files and parse filenames
    data_dir = Path(__file__).parent.parent / "data" / "extracted"

    files = sorted(data_dir.glob("*.jsonl"))

    # Parse filenames: {type}_{book}_{chapter}.jsonl
    def parse_filename(p):
        name = p.stem
        parts = name.split("_")
        type_ = parts[0]  # dialogue, characters, narrative
        chapter = parts[-1]  # ch01, ch02, intro, etc.
        book = "_".join(parts[1:-1])  # everything in between
        return {"type": type_, "book": book, "chapter": chapter, "path": p}

    file_info = [parse_filename(f) for f in files]

    types = sorted(set(f["type"] for f in file_info))
    books = sorted(set(f["book"] for f in file_info))
    return books, file_info, types


@app.cell
def _(books, mo, types):
    type_dropdown = mo.ui.dropdown(options=types, value=types[0] if types else None, label="Type")
    book_dropdown = mo.ui.dropdown(options=books, value=books[0] if books else None, label="Book")
    return book_dropdown, type_dropdown


@app.cell
def _(book_dropdown, file_info, type_dropdown):
    # Get chapters for selected type and book
    chapters = sorted(
        set(
            f["chapter"]
            for f in file_info
            if f["type"] == type_dropdown.value and f["book"] == book_dropdown.value
        ),
        key=lambda x: (0 if x == "intro" else 1, x),
    )
    return (chapters,)


@app.cell
def _(chapters, mo):
    chapter_dropdown = mo.ui.dropdown(
        options=chapters, value=chapters[0] if chapters else None, label="Chapter"
    )
    return (chapter_dropdown,)


@app.cell
def _(book_dropdown, chapter_dropdown, mo, type_dropdown):
    mo.hstack([type_dropdown, book_dropdown, chapter_dropdown], justify="start", gap=1)
    return


@app.cell
def _(book_dropdown, chapter_dropdown, file_info, json, pd, type_dropdown):
    # Find matching file and load data
    matching = [
        f
        for f in file_info
        if f["type"] == type_dropdown.value
        and f["book"] == book_dropdown.value
        and f["chapter"] == chapter_dropdown.value
    ]

    entries = []
    if matching:
        with open(matching[0]["path"]) as f:
            for i, line in enumerate(f):
                if line.strip():
                    entry = json.loads(line)
                    entry["_idx"] = i
                    entries.append(entry)

    df = pd.DataFrame(entries) if entries else pd.DataFrame()
    return (df,)


@app.cell
def _(df, mo, pd, type_dropdown):
    # Create preview dataframe with truncated content
    def truncate(text, max_len=80):
        if not isinstance(text, str):
            return text
        return text[:max_len] + "..." if len(text) > max_len else text

    if not df.empty:
        preview_df = df.copy()
        # Determine main content column based on type
        content_col = (
            "dialogue"
            if type_dropdown.value == "dialogue"
            else "moment"
            if type_dropdown.value == "characters"
            else "passage"
            if type_dropdown.value == "narrative"
            else None
        )

        # Truncate text columns for preview
        for col in preview_df.columns:
            if preview_df[col].dtype == object:
                preview_df[col] = preview_df[col].apply(lambda x: truncate(x, 60))

        table = mo.ui.table(
            preview_df,
            selection="single",
            page_size=15,
        )
    else:
        preview_df = pd.DataFrame()
        table = mo.md("*No data found*")
    return (table,)


@app.cell
def _(mo, table):
    mo.vstack([mo.md("### Extractions"), table])
    return


@app.cell
def _(df, mo, table):
    if table.value is not None and len(table.value) > 0:
        idx = table.value.iloc[0]["_idx"]
        record = df[df["_idx"] == idx].iloc[0].to_dict()
        output = "\n\n".join(f"**{k}:** {v}" for k, v in record.items() if not k.startswith("_"))
    else:
        output = "*Select a row to see details*"
    mo.md(output)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
