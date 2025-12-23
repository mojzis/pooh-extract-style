import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import json
    import os

    return json, os


@app.cell
def _(os):
    base_path = "data/extracted/"
    extra = os.listdir(base_path)
    types = set([ e.split("_")[0] for e in extra])
    types
    return base_path, extra


@app.cell
def _(extra):
    dia = [e for e in extra if e.startswith("dialogue")]

    return (dia,)


@app.cell
def _(base_path, dia, json):
    with open(f"{base_path}{dia[0]}") as f:
        a = json.load(f)

    a
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
