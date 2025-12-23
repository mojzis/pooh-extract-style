import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import json
    from pathlib import Path
    import pandas as pd
    import plotly.express as px
    import plotly.graph_objects as go
    return Path, json, mo, pd, px


@app.cell
def _(Path, json, pd):
    # Load all extracted files
    data_dir = Path(__file__).parent.parent / "data" / "extracted"
    files = sorted(data_dir.glob("*.jsonl"))

    all_entries = []
    for f in files:
        name = f.stem
        parts = name.split("_")
        type_ = parts[0]
        chapter = parts[-1]
        book = "_".join(parts[1:-1])

        with open(f) as fp:
            for line in fp:
                if line.strip():
                    entry = json.loads(line)
                    entry["_type"] = type_
                    entry["_book"] = book
                    entry["_chapter"] = chapter
                    all_entries.append(entry)

    df = pd.DataFrame(all_entries)
    return (df,)


@app.cell
def _(df, mo):
    mo.md(f"## Extraction Statistics\n\nTotal entries: **{len(df)}**")
    return


@app.cell
def _(df, mo):
    # Extractions per character by type
    counts = df.groupby(["character", "_type"]).size().reset_index(name="count")
    pivot = counts.pivot(index="character", columns="_type", values="count").fillna(0).astype(int)
    pivot["total"] = pivot.sum(axis=1)
    pivot = pivot.sort_values("total", ascending=False)

    mo.vstack([
        mo.md("### Extractions per Character by Type"),
        mo.ui.table(pivot.reset_index(), page_size=20)
    ])
    return


@app.cell
def _(df):
    # Prepare dialogue data for charts
    dialogue_df = df[df["_type"] == "dialogue"].copy()
    dialogue_df["length"] = dialogue_df["dialogue"].str.len()
    dialogue_df["word_count"] = dialogue_df["dialogue"].str.split().str.len()
    dialogue_df = dialogue_df.dropna(subset=["length", "character"])

    # Top 5 characters by dialogue count
    top_chars = dialogue_df["character"].value_counts().head(5).index.tolist()
    chart_df = dialogue_df[dialogue_df["character"].isin(top_chars)][["character", "length", "word_count"]].copy()

    # Order by median length for better visualization
    char_order = chart_df.groupby("character")["length"].median().sort_values(ascending=False).index.tolist()
    # Order by total words
    char_order_words = chart_df.groupby("character")["word_count"].sum().sort_values(ascending=False).index.tolist()
    return char_order, char_order_words, chart_df


@app.cell
def _(char_order, chart_df, mo, px):
    # Histogram per character
    hist_fig = px.histogram(
        chart_df,
        x="length",
        color="character",
        facet_row="character",
        category_orders={"character": char_order},
        nbins=40,
        title="Dialogue Length Distribution by Character",
        labels={"length": "Dialogue Length (chars)", "count": "Count"},
        height=800,
    )
    hist_fig.update_layout(showlegend=False)
    hist_fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1]))
    hist_fig.update_xaxes(range=[0, 500])  # Focus on typical range

    mo.vstack([
        mo.md("### Dialogue Length Histogram (Top 5 Characters)"),
        hist_fig
    ])
    return


@app.cell
def _(char_order, chart_df, mo, px):
    # Violin plot - character length
    violin_fig = px.violin(
        chart_df,
        x="character",
        y="length",
        color="character",
        category_orders={"character": char_order},
        box=True,
        points="outliers",
        title="Dialogue Length Distribution (chars)",
        labels={"length": "Dialogue Length (chars)", "character": "Character"},
        height=700,
    )
    violin_fig.update_layout(showlegend=False)
    violin_fig.update_yaxes(range=[0, 600])

    mo.vstack([
        mo.md("### Dialogue Character Length (Top 5)"),
        violin_fig
    ])
    return


@app.cell
def _(char_order_words, chart_df, mo, px):
    # Violin plot - word count
    violin_words = px.violin(
        chart_df,
        x="character",
        y="word_count",
        color="character",
        category_orders={"character": char_order_words},
        box=True,
        points="outliers",
        title="Dialogue Word Count Distribution",
        labels={"word_count": "Word Count", "character": "Character"},
        height=700,
        template="presentation",
    )
    violin_words.update_layout(showlegend=False)
    violin_words.update_yaxes(range=[0, 120])

    mo.vstack([
        mo.md("### Dialogue Word Count (Top 5)"),
        violin_words
    ])
    return


@app.cell
def _(char_order_words, chart_df, mo, px):
    # Violin plot - word count (log scale)
    violin_words_log = px.violin(
        chart_df,
        x="character",
        y="word_count",
        color="character",
        category_orders={"character": char_order_words},
        box=True,
        points="outliers",
        title="Dialogue Word Count Distribution (Log Scale)",
        labels={"word_count": "Word Count", "character": "Character"},
        height=700,
        template="presentation",
        log_y=True,
    )
    violin_words_log.update_layout(showlegend=False)

    mo.vstack([
        mo.md("### Dialogue Word Count - Log Scale (Top 5)"),
        violin_words_log
    ])
    return


@app.cell
def _(df, mo):
    # Average dialogue length per character
    dialogue_only = df[df["_type"] == "dialogue"].copy()
    dialogue_only["length"] = dialogue_only["dialogue"].str.len()
    dialogue_only["word_count"] = dialogue_only["dialogue"].str.split().str.len()

    avg_length = dialogue_only.groupby("character").agg(
        count=("length", "count"),
        total_words=("word_count", "sum"),
        avg_chars=("length", "mean"),
        median_chars=("length", "median"),
        max_chars=("length", "max"),
        avg_words=("word_count", "mean"),
        median_words=("word_count", "median"),
        max_words=("word_count", "max"),
    ).round(1).sort_values("total_words", ascending=False)

    mo.vstack([
        mo.md("### Dialogue Statistics per Character"),
        mo.ui.table(avg_length.reset_index(), page_size=20)
    ])
    return


if __name__ == "__main__":
    app.run()
