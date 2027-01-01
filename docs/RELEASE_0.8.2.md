# Farinam Lab 0.8.2

[Download the examples](downloads/v082.ipynb) · [Install from PyPI](https://pypi.org/project/farinam-lab/0.8.2/)

## Install or update

```bash
python -m pip install -U farinam-lab
```

For interactive charts in a notebook, use `python -m pip install -U "farinam-lab[plotly]"` in the kernel's environment. Restart the kernel after updating.

## One notebook pattern for axes-based charts

| Scope | How to set it |
| --- | --- |
| Notebook defaults | Call `fl.setup(...)` in a setup cell before drawing. |
| Panel position | Pass `ax=fl.at(row, column)`. Positions start at one. Use the same cell for one grid. |
| Panel title and labels | Use `ax.set(title=..., xlabel=..., ylabel=...)` on that axis. |
| Whole figure | Call `fl.setup(...)` after plotting in the same cell. A common limit overrides the individual limits on that grid. |
| Next cell | The previous grid is finished. Notebook defaults remain in effect. |

Seaborn and Matplotlib axes and the Waterfall, Funnel, Bullet and Control helpers use the same grid. Use `y_lim` for vertical amounts and `x_lim` for horizontal amounts. Both options refer to the displayed axis. A single final `interactive=True` selects Plotly for the whole grid. Set it to `False` for static output.

### Example with two waterfalls

Run this setup cell once.

```python
import pandas as pd
import farinam_lab as fl

fl.setup(theme="light", preset="story", interactive=True)
```

Run the following code in one cell. Each opening amount is followed by signed changes. The helper calculates the final column. The `total` argument supplies its name.

```python
for col, (period, start, change) in enumerate([("A", 90, 12), ("B", 105, -7)], 1):
    steps = pd.DataFrame({"step": ["Opening", "Change"], "amount": [start, change]})
    ax = fl.at(1, col)
    fl.waterfall(steps, x="step", y="amount", total="Closing", ax=ax)
    ax.set(title=period, ylabel="Amount")

fl.setup(title="Change by period", y_lim=(0, 130), source="Illustrative data")
```

### Example with monthly bars

The example uses a DataFrame with the string columns `year` and `month` and a numeric column `amount`. A missing month keeps an empty slot. Choose bounds that include the values and any uncertainty intervals.

```python
import seaborn as sns

for i, year in enumerate(["2023", "2024", "2025", "2026"]):
    ax = fl.at(i // 2 + 1, i % 2 + 1)
    sns.barplot(
        data=df[df["year"] == year],
        x="month", y="amount",
        order=[f"{m:02}" for m in range(1, 13)],
        estimator="sum", errorbar=None, ax=ax,
    )
    ax.set(title=year, xlabel="Month", ylabel="Amount")

fl.setup(title="Monthly totals by year", y_lim=(0, 30_000_000))
```

For panels with nonnegative values, an alternative automatic ceiling is `max(ax.get_ylim()[1] for ax in axes)` after collecting the populated axes. For signed data, also use the smallest lower bound. Keep panels with different units on separate scales.

### Top five within each year

If `year` is on the x-axis and color represents a product, rank the bars **within each year**. Seaborn calculates the median for each product and year. Add the final line in the same cell.

```python
sns.barplot(
    data=sales, x="year", y="amount", hue="product",
    estimator="median", errorbar=None,
)
fl.setup(top=5, rank_scope="within_x", sort="desc")
```

This keeps the five highest finite estimates for each year, sorted from highest to lowest within the year. Omit `sort` to keep hue order, or use `sort="asc"` to reverse the display order. The selected bars expand to use the available width. Products keep their color across years. Use `top_hue=5` for a single set of products across all years.

For a separate panel per year, use the same ranking on each axis. In this example, the amounts are positive and four years fit in a 2 × 2 grid.

```python
for i, (year, part) in enumerate(sales.groupby("year")):
    ax = fl.at(i // 2 + 1, i % 2 + 1)
    sns.barplot(
        data=part, x="amount", y="product",
        estimator="median", errorbar=None, ax=ax,
    )
    ax.set(title=str(year), xlabel="Amount", ylabel="")

fl.setup(top=5, sort="desc", x_lim=(0, 130))
```

## Layout changes

The Plotly and all-features extras include nbformat for notebook display. On automatic grids, long panel headings wrap, crowded monthly values rotate, and line-end labels keep their vertical order.

When all panels use the same units, you can also set a fixed scale with `fl.setup(y_lim=(0, 30_000_000))` after plotting. Choose a maximum that covers the data. Automatic interactive grids created with `fl.at` use the notebook's available width. Pass `size=(11, 8)` to request fixed dimensions. Static titles follow the chart theme even when the notebook uses a different theme.

- Default dodged Seaborn bars get a small gap when the bars touch. An explicit width or gap is preserved. Reset restores the previous geometry.
- For one category with at least five identified series, interactive output can label each bar on the axis. Choose `legend=True` to keep the key. Automatic headings identify the series with the highest displayed amount.
- The story preset can label all twelve months. Use `max_labels` for a smaller budget or `show_marker=False` to hide the labels.
- Supported simple Seaborn intervals follow the corresponding bar. Histogram tooltips retain the bin bounds while the bar shows the value.
- Interactive source captions have reserved space. Line callouts are checked against the paths in the exported panel. Titled grids have more space between rows.
