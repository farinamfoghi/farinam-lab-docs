---
hide:
  - navigation
  - toc
---

# Farinam Lab

## Turn Seaborn & Matplotlib plots into decision-ready charts in one line.

Keep your plotting code. Call `ax.fl.setup()` to add targets, rankings, correlation masks, outlier IDs, Persian/RTL labels, or Plotly interactivity.

[Install from PyPI](https://pypi.org/project/farinam-lab/0.8.3/){ .md-button .md-button--primary }
[Official product page](https://reasonandresult.com/research-and-tools/farinam-lab/){ .md-button }

## Rank bars within each year

After a grouped Seaborn bar chart, call `fl.setup(top=5, sort="asc")` in the same cell. The five largest values in each year appear in ascending order, with no gaps for missing suppliers.

[Try the example](RELEASE_0.8.3.md) · [Download the notebook](downloads/v083.ipynb)

## Compare charts on the same scale

Place each panel with `ax=fl.at(row, column)`. Set its title with `ax.set(title=...)`. Finish the cell with `fl.setup(y_lim=(0, 130))` to give every panel the same vertical range. Use `x_lim` for horizontal bars.

[Compare waterfalls](RELEASE_0.8.2.md)

### Put two charts in one cell

Use `fl.at(1, 1)` for the first chart and `fl.at(1, 2)` for the second. Start a new cell for a fresh figure. Use `fl.grid()` when you want to keep adding panels across cells.

[Grid notebook](downloads/v082.ipynb) · [Chart gallery](chart-catalog-v080.html) · [Visual advisor](hint-v080.html) · [Decision charts](guides/v080-preview.md) · [0.8.3 release notes](RELEASE_0.8.3.md)

![Import quantities and monthly orders side by side using illustrative data](images/v081/paired-plots.png)

## Install Farinam Lab 0.8.3

```bash
pip install -U farinam-lab==0.8.3
```

```python
import seaborn as sns
import farinam_lab as fl
ax = sns.barplot(x=["Home", "Electronics", "Toys", "Sports"],
                 y=[48000, 81000, 29000, 58000], color="#4274da")
ax.fl.setup(unit="$", horiz_line={"Target": 65000})
```

![Before and after: only Electronics exceeds the $65,000 target](images/hero-target-before-after.png)

<div class="grid cards" markdown>

- **[Quickstart](QUICKSTART.md)**

    Install, annotate your first chart, and build a dashboard.

- **[Practical workflows](guides/analysis-workflows.md)**

    Rank categories and hue groups, mask correlations, and review outliers.

- **[API reference](reference/native-accessor.md)**

    Find supported options, signatures, methods and limitations.

</div>

[راهنمای فارسی](QUICKSTART.fa.md) · [آموزش عملی فارسی](guides/analysis-workflows.fa.md) · [Visual tutorial](TUTORIAL.md) · [Chart gallery](gallery/index.md)

For optional capabilities, install:

```bash
pip install -U "farinam-lab[plotly,stats,rtl]==0.8.3"
```

Farinam Lab runs locally with no automatic data uploads. Static charts stay native and interactive conversion is opt-in. See the [software license](SOFTWARE-LICENSE.md) and [supported charts and limits](CHART_SUPPORT.md).
