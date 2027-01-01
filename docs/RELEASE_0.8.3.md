# Farinam Lab 0.8.3

[Download the examples](downloads/v083.ipynb) · [Install from PyPI](https://pypi.org/project/farinam-lab/0.8.3/) · [Grid examples](RELEASE_0.8.2.md)

## Rank the largest categories in each group

Install in the active environment and restart the notebook kernel.

```bash
python -m pip install -U "farinam-lab[plotly]"
```

This example uses fictional order values. One supplier is missing in the second year. The ranking uses the median shown by Seaborn. A supplier with no observation takes no space in its group.

```python
import pandas as pd
import seaborn as sns
import farinam_lab as fl

fl.setup(theme="light", preset="story", interactive=False)

df = pd.DataFrame({
    "year": ["2025"] * 6 + ["2026"] * 5,
    "supplier": list("ABCDEF") + list("ABCDF"),
    "amount": [40, 61, 58, 97, 82, 72, 81, 64, 37, 91, 56],
})
```

Run the next cell after the setup cell. The first year keeps D, E, F, B and C. With `sort="asc"`, C appears first and D last. The second year keeps all five available suppliers.

```python
sns.barplot(
    data=df, x="amount", y="year", hue="supplier",
    estimator="median", errorbar=None,
)
fl.setup(top=5, sort="asc", title="Five largest suppliers per year")
```

Switching the axes does not change the selection. Use `bottom=5` for the five smallest or `rank_scope="global"` to rank across the whole chart. Set `top=10` or `top=100` with the same syntax. A group with fewer rows keeps only its existing bars. For many labels, horizontal bars usually fit a notebook better. Use `max_labels` for an explicit cap or `show_marker=False` to hide values.

```python
sns.barplot(
    data=df, x="year", y="amount", hue="supplier",
    estimator="median", errorbar=None,
)
fl.setup(top=5, sort="desc", interactive=True)
```

## Apply ranking to just one panel

Give each chart its own `ax`. Pass the year sequence to Seaborn before plotting. A call on `right.fl` ranks only the right-hand bars. Use this example with the sample data above.

```python
years = sorted(df["year"].dropna().unique(), key=int)
left = sns.barplot(
    data=df, x="year", y="amount", order=years,
    estimator="median", errorbar=None, ax=fl.at(1, 1),
)
right = sns.barplot(
    data=df, y="supplier", x="amount",
    estimator="median", errorbar=None, ax=fl.at(1, 2),
)
right.fl.setup(bottom=3, sort="asc", interactive=False)
fl.setup(interactive=True)
```

The left panel shows years in chronological order. The right panel shows the three lowest supplier medians across both years. Use `fl.setup(interactive=False)` on the last line for a static grid. Keeping the panel step static lets the final call display both panels together. Calling `right.figure.fl.setup(...)` reapplies settings to the whole figure.

## Other changes

- `fl.pareto` and `fl.dumbbell` accept `theme`, `palette`, `source` and `interactive`. You can also use `.fl.to_plotly()` after drawing.
- Faceted bar charts retain category names when applying `top` and switching to Plotly.
- On horizontal bars, `horiz_line="mean"` and `horiz_line="median"` follow the numeric x-axis.
- `diff=True` labels complete pairs only. A missing observation does not count as zero.
- `pct_change=True` compares the start and end of up to four lines. For more lines it selects the greatest final value with a defined change. Use `line_color` to choose a series. A zero baseline has no defined percentage change.
- A bullet chart keeps rows with zero or negative targets and omits the percentage for those rows.
- Try `fl.hint("grid", lang="fa")` for a Persian guide. The advisor also understands `dashboard` and `at`.

## Import compatibility

The 17 main functions appear in completion lists and wildcard imports. Older functions remain available by name. If your notebook relied on `from farinam_lab import *` for a helper such as `label_bars`, import that name explicitly. Editors can read the bundled signatures for `fl.setup` without loading the plotting libraries.
