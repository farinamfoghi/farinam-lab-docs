# Farinam Lab

**Turn Seaborn & Matplotlib plots into decision-ready charts in one line.**

Keep your plotting code. Call `ax.fl.setup()` to add targets, rankings, correlation masks, outlier IDs, Persian/RTL labels, or Plotly interactivity.

[![PyPI](https://img.shields.io/pypi/v/farinam-lab)](https://pypi.org/project/farinam-lab/)
[![Python 3.10–3.14](https://img.shields.io/badge/Python-3.10--3.14-376dd4)](https://pypi.org/project/farinam-lab/)
[![Documentation](https://img.shields.io/badge/docs-Farinam%20Lab-0b162c)](https://farinamfoghi.github.io/farinam-lab-docs/)

![Before and after: only Electronics exceeds the $65,000 target](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/hero-target-before-after.png)

## New in 0.8.3

The package lists 17 common functions in completion menus. Existing named imports such as `from farinam_lab import add_refline` still work. Wildcard imports now include only those 17 names. Editors can read the bundled signatures without importing plotting libraries.

Use `fl.hint("grid", lang="fa")` for the Persian layout guide. For a dashboard in one notebook cell, pass `ax=fl.at(1, 1)` and `ax=fl.at(1, 2)`. Pareto and dumbbell charts now accept the same theme, palette, source and interactive settings as waterfall charts.

On grouped bars, missing groups leave no empty slots under automatic dodging. Differences compare only complete pairs. On horizontal bars, `horiz_line="mean"` or `"median"` uses the numeric x-axis. Facet rankings apply to each panel independently. Bullet charts show attainment only for positive targets.

For multi-series lines, `pct_change=True` shows up to four series. With more than four, it follows the series with the greatest final value among those with a defined change. Use `line_color={"Sales": "blue"}` to choose a series explicitly.

After a grouped bar chart, use `fl.setup(top=5, sort="asc")` to choose the five largest values **per category**, then arrange those five from lowest to highest. This works in both orientations. Groups with fewer observations retain only their actual bars. Use `bottom` for the smallest values or `rank_scope="global"` to select across the whole chart. Explicit `within_x` and `within_hue` still work. With automatic sizing the canvas adapts to the number of bars. Use `max_labels` to cap the number of values or `show_marker=False` to hide them.

Very dense vertical charts may scroll horizontally to keep neighboring labels readable. For a long list, put the numerical measure on the x-axis to read the values down the page.

[Try ranked bars](docs/RELEASE_0.8.3.md) · [Download the notebook](examples/v083.ipynb)

## New in 0.8.2

Use `ax=fl.at(row, column)` to put Seaborn plots and waterfall, funnel, bullet or control charts in the same notebook grid. Set each panel title with `ax.set(title=...)`. To compare vertical values on the same scale, finish the cell with `fl.setup(y_lim=(0, 130))`. Choose a limit that covers your data. Use `x_lim` for horizontal bars.

After a grouped bar chart, add `fl.setup(top=5, rank_scope="within_x", sort="desc")` to show the five largest bars in each category, sorted from highest to lowest. The selected bars share the available space.

[Try the grid examples](https://farinamfoghi.github.io/farinam-lab-docs/RELEASE_0.8.2/) · [Download the notebook](https://farinamfoghi.github.io/farinam-lab-docs/downloads/v082.ipynb)

## Grid notebooks

Place two plots side by side with `ax=fl.at(1, 1)` and `ax=fl.at(1, 2)` in one notebook cell. For a dashboard you can edit later, start with `g = fl.grid()` and add panels as you need them. Each new position expands the grid.

[Run the grid notebook](examples/v081.ipynb) · [See what changed](docs/RELEASE_0.8.3.md) · [Browse the chart gallery](https://farinamfoghi.github.io/farinam-lab-docs/chart-catalog-v080.html)

For chart selection, try `fl.hint(df)`. The [decision chart notebook](examples/v080.ipynb) shows how to compare actuals with targets, explain changes and track conversion. The [chart guide](docs/guides/v080-preview.md) covers palettes and local settings.

## Install

```bash
pip install -U farinam-lab==0.8.3
```

For optional Plotly interactivity, statistical overlays and Persian/Arabic text shaping:

```bash
pip install -U "farinam-lab[plotly,stats,rtl]==0.8.3"
```

## Quickstart

```python
import seaborn as sns
import farinam_lab as fl

ax = sns.barplot(x=["Home", "Electronics", "Toys", "Sports"],
                 y=[48000, 81000, 29000, 58000], color="#4274da")
ax.fl.setup(unit="$", horiz_line={"Target": 65000})
```

Run in a Jupyter notebook (or use `matplotlib.pyplot.show()` in a script). Import Farinam Lab before plotting to enable supported source-data bindings. The original Seaborn/Matplotlib chart remains native.

## Six ways to enhance your charts

Use these controls on an appropriate native chart; no replacement plotting API is required.

| Goal | One-line enhancement |
| --- | --- |
| Add a target | `ax.fl.setup(unit="$", horiz_line={"Target": 65000})` |
| Filter and rank categories | `ax.fl.setup(top=5, top_labels=3)` |
| Mask a correlation matrix | `ax.fl.setup(mask_upper=True)` |
| Record verified boxplot outliers | `ax.fl.setup(outliers="add", id_col="id")` |
| Shape Persian/Arabic labels | `ax.fl.setup(rtl=True)` |
| Convert to interactive Plotly | `fig = ax.fl.to_plotly()` |

`top` ranks supported rendered bar/count estimates; `top_labels` can select annotations without removing observations. Outlier actions require verified source data and never change it. For a dashboard, use `g = fl.grid(...)` and `g.fl.setup()`. The optional Plotly conversion keeps the original Matplotlib figure unless explicitly closed.

## Learn and explore

- [Official product page](https://reasonandresult.com/research-and-tools/farinam-lab/) · [Documentation](https://farinamfoghi.github.io/farinam-lab-docs/) · [PyPI](https://pypi.org/project/farinam-lab/) · [Public documentation repository](https://github.com/farinamfoghi/farinam-lab-docs)
- [Quickstart](https://farinamfoghi.github.io/farinam-lab-docs/QUICKSTART/) · [Practical workflows](https://farinamfoghi.github.io/farinam-lab-docs/guides/analysis-workflows/) · [API reference](https://farinamfoghi.github.io/farinam-lab-docs/reference/native-accessor/)
- [راهنمای فارسی](https://farinamfoghi.github.io/farinam-lab-docs/QUICKSTART.fa/) · [آموزش عملی فارسی](https://farinamfoghi.github.io/farinam-lab-docs/guides/analysis-workflows.fa/)
- [Quickstart notebook (Colab)](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/quickstart.ipynb) · [Analysis workflows (Colab)](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/analysis-workflows.ipynb) · [Interactive notebook (Colab)](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/interactive_demo.ipynb)
- [Chart gallery](https://farinamfoghi.github.io/farinam-lab-docs/gallery/) · [Supported charts and limits](https://farinamfoghi.github.io/farinam-lab-docs/CHART_SUPPORT/) · [0.8.2 release notes](https://farinamfoghi.github.io/farinam-lab-docs/RELEASE_0.8.2/) · [Report an issue](https://github.com/farinamfoghi/farinam-lab-docs/issues)

## License

This public repository contains documentation, examples and notebooks; those materials are MIT-licensed unless otherwise noted. The Farinam Lab software from version 0.5.0 is distributed under the [Proprietary Free-Use License](https://farinamfoghi.github.io/farinam-lab-docs/SOFTWARE-LICENSE/), including free personal, educational, research and commercial use of official unmodified wheels. Previously granted MIT rights remain intact. Fonts retain their separate licenses.

Farinam Lab runs locally; it does not automatically transmit your data. Copyright © 2026 Farinam Foghi.
