---
name: marimo-notebook
description: Create marimo reactive notebooks. Use when asked to create notebooks, data visualizations, interactive dashboards, or exploratory data analysis tools.
allowed-tools: Read, Write, Bash
---

# Marimo Notebook Creation

Create reactive Python notebooks with marimo.

## Basic Structure

```python
import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    # other imports
    return mo,  # always return imported names


@app.cell
def _(mo):
    # cell code here
    return  # return any names other cells need


if __name__ == "__main__":
    app.run()
```

## Key Rules

1. **Return statement required**: Every cell must end with `return` (even if empty)
2. **Explicit dependencies**: Cell function parameters declare dependencies on other cells' outputs
3. **Output is last expression**: The displayed output is the last expression in the cell (not inside conditionals)
4. **Linter modifies returns**: marimo's linter will adjust return statements - don't fight it

## UI Components

### Text Input
```python
@app.cell
def _(mo):
    name = mo.ui.text(label="Name", placeholder="Enter name...")
    name
    return (name,)
```

### Text Area
```python
@app.cell
def _(mo):
    content = mo.ui.text_area(label="Content", rows=10)
    content
    return (content,)
```

### Dropdown
```python
@app.cell
def _(mo):
    options = ["a", "b", "c"]
    dropdown = mo.ui.dropdown(options=options, value=options[0], label="Choose")
    dropdown
    return (dropdown,)
```

### Table (selectable)
```python
@app.cell
def _(df, mo):
    table = mo.ui.table(df, selection="single", page_size=15)
    table
    return (table,)

@app.cell
def _(table):
    # Access selection
    if table.value is not None and len(table.value) > 0:
        selected = table.value.to_dict(orient="records")[0]
    return
```

### Button with State
```python
@app.cell
def _(mo):
    click_count, set_click_count = mo.state(0)
    return click_count, set_click_count

@app.cell
def _(mo, set_click_count):
    btn = mo.ui.button(label="Click", on_click=lambda _: set_click_count(lambda n: n + 1))
    btn
    return

@app.cell
def _(click_count):
    if click_count() > 0:
        # do something on click
        pass
    return
```

## Layout

```python
mo.vstack([item1, item2])  # vertical stack
mo.hstack([item1, item2], justify="start", gap=1)  # horizontal
mo.md("### Markdown title")  # markdown
```

## Conditional Output Pattern

**Wrong** (output inside conditional):
```python
if condition:
    mo.md("result")  # Won't display!
```

**Correct** (prepare value, output last):
```python
if condition:
    output = mo.md("result")
else:
    output = mo.md("no result")
output  # This displays
```

## Charts with Plotly

```python
@app.cell
def _():
    import plotly.express as px
    return (px,)

@app.cell
def _(data, mo, px):
    fig = px.violin(
        data,
        x="category",
        y="value",
        color="category",
        box=True,
        points="outliers",
        height=700,
        template="presentation",  # cleaner look
    )
    fig.update_layout(showlegend=False)

    mo.vstack([
        mo.md("### Chart Title"),
        fig
    ])
    return
```

### Avoid NaN in charts
Filter to only needed columns before passing to plotly:
```python
chart_df = df[["col1", "col2"]].dropna()
```

## Data Loading Pattern

```python
@app.cell
def _(Path, json, pd):
    data_dir = Path(__file__).parent.parent / "data"
    files = sorted(data_dir.glob("*.jsonl"))

    entries = []
    for f in files:
        with open(f) as fp:
            for line in fp:
                if line.strip():
                    entries.append(json.loads(line))

    df = pd.DataFrame(entries)
    return (df,)
```

## Validation

```bash
marimo check notebooks/mynotebook.py
marimo edit notebooks/mynotebook.py  # run interactively
```
