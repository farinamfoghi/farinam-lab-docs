# Farinam Lab 0.8.1

This release combines the [new chart types, palettes and advisor](RELEASE_0.8.0.md) with expanding layouts, per-chart settings and more legible labels. The examples below use synthetic data.

```bash
python -m pip install -U "farinam-lab[plotly,stats,rtl]==0.8.1"
```

Restart the notebook kernel after upgrading. [Download the grid notebook](downloads/v081.ipynb) · [Try the decision charts](downloads/v080.ipynb) · [Compare the charts](chart-catalog-v080.html) · [View files on PyPI](https://pypi.org/project/farinam-lab/0.8.1/#files)

## Put two charts in one notebook cell

Pass a one-based row and column to `fl.at()`. The two plots below share a figure. The next notebook cell starts a new figure. In a script, call `plt.show()` to finish the current figure. `fl.reset()` also clears the shortcut.

```python
import pandas as pd
import seaborn as sns
import farinam_lab as fl

df = pd.DataFrame({
    "Country": ["Honduras", "Papua New Guinea", "Peru", "Kenya"],
    "Imports Qty": [1_740_000, 2_070_000, 1_600_000, 1_390_000],
})
ts = pd.DataFrame({"month": [1, 2, 3], "orders": [12, 17, 14]})
fl.setup(source="Illustrative data", palette="atelier")
sns.barplot(data=df, x="Country", y="Imports Qty", errorbar=None, ax=fl.at(1, 1))
sns.lineplot(data=ts, x="month", y="orders", ax=fl.at(1, 2))
```

## Keep a dashboard for editing and export

Use `g = fl.grid()` for a named figure. The grid grows to the largest requested row and column and keeps each existing Axes object. Unused slots have no visible axes. With an expanding grid, `size=(width, height)` gives the initial size of one panel in inches. Explicit dimensions such as `fl.grid(row=2, cols=2)` and mosaics such as `fl.grid("AB / CC")` still define fixed layouts.

```python
g = fl.grid()
sns.barplot(data=df, x="Imports Qty", y="Country", errorbar=None, ax=g(1, 1))
sns.lineplot(data=ts, x="month", y="orders", ax=g(1, 2))
sns.boxplot(data=df, y="Imports Qty", ax=g(2, 1))
g(1, 2).fl.setup(title="Monthly orders", source=None)
g.fl.setup(title="Executive Dashboard", legend="shared")
g.fl.save("dashboard.png")
g.fl.to_plotly()
```

In Jupyter, you can display a grid first and call `g.fl.to_plotly()` in the next cell. The converter keeps annotations even when inline display has detached the original renderer.

Use `g.fl.setup(interactive=True)` to return a Plotly figure and close the static figure in one step. Calling `g.fl.to_plotly()` separately keeps the original available.

## Update notebook defaults in place

```python
fl.setup(palette="nordic", title="auto", source="ERP", preset="slide")
fl.setup(sort=True, top=10)
```

The second call keeps the earlier palette, title, source and preset. It also preserves an existing `interactive` or `auto` setting. Both calls return `None`. Use `fl.setup(top=None, sort=False)` to clear the ranking, or `fl.reset()` for a fresh session. In mixed Matplotlib grids, inherited category ranking applies to bar and count panels. Explicitly requesting category filtering on a line chart still raises an error.

## Change just the chart in this cell

With notebook auto-apply enabled, put the options **after** the plot in the same cell. The following three cells demonstrate the difference.


**Cell 1** sets notebook defaults.

```python
fl.setup(interactive=True, source="ERP")
```

**Cell 2** sorts and keeps the ten largest totals for this chart. The chart inherits the notebook source and interactive output.

```python
sns.barplot(data=df, y="Country", x="Imports Qty", estimator="sum", errorbar=None)
fl.setup(sort=True, top=10)
```

**Cell 3** uses the notebook defaults again, including any earlier global filters.

```python
sns.barplot(data=df, y="Country", x="Imports Qty", estimator="sum", errorbar=None)
```

A settings-only cell updates the notebook. A trailing `fl.setup()` after a pending plot affects only the active figure. Other figures in the same cell keep the notebook defaults. Use `ax.fl.setup()` to target one panel of a dashboard. Session controls such as `auto`, `profile` and `reset` are global. Scripts retain the normal persistent `fl.setup()` behavior.

For example, set `fl.setup(bar_color="red")` at the top. A trailing `fl.setup(sort=True, top=10)` retains red. A trailing `fl.setup(bar_color="blue")` changes the current figure to blue. The next bar chart is red again.

When interactive output is active, the inline display hook converts the chart before Matplotlib flushes its PNG. The end-of-cell hook covers frontends with a different display order. A bare Seaborn expression can also show its usual text representation. Assign it to a variable to hide that text.

## Read labels on a compact chart

After sorting and filtering, automatic tick layout measures rendered labels with a four-pixel clearance. It wraps multi-word names first, then rotates crowded labels 35 degrees and adjusts spacing. Plotly can readjust the angle if the display narrows after conversion. Use `rotate_x=0` to keep ticks horizontal. Compact bar labels share precision so that 1.74M, 2.07M, 1.60M and 1.39M line up. Use `decimals=1` for one decimal or `compact=False` for full values.

![Country labels wrap and compact bar values share two decimal places. The data are illustrative.](images/v081/country-labels.png)
