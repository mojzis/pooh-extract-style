import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from pathlib import Path
    return Path, mo


@app.cell
def _(mo):
    filename = mo.ui.text(label="Filename", placeholder="output.txt")
    text = mo.ui.text_area(label="Text", placeholder="Enter text here...", rows=10)
    mo.vstack([filename, text])
    return filename, text


@app.cell
def _(mo):
    click_count, set_click_count = mo.state(0)
    return click_count, set_click_count


@app.cell
def _(mo, set_click_count):
    save_btn = mo.ui.button(label="Save", on_click=lambda _: set_click_count(lambda n: n + 1))
    save_btn
    return


@app.cell
def _(Path, click_count, filename, mo, text):
    result = ""
    if click_count() > 0 and filename.value and text.value:
        path = Path(filename.value)
        path.write_text(text.value)
        result = f"Saved to {path.absolute()}"
    mo.md(result)
    return


if __name__ == "__main__":
    app.run()
