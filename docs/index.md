# Farinam Lab

**New in 0.7.0:** [Practical English guide](guides/analysis-workflows.md) · [آموزش عملی فارسی](guides/analysis-workflows.fa.md) · [What changed](RELEASE_0.7.0.md).


> This is the public documentation and example repository for Farinam Lab. From v0.5.0, the implementation is distributed as proprietary free-use binary wheels. The use of the tool and the sharing of user-created outputs are free, including commercial client work.


**Start here:** [Visual Step-by-Step Tutorial (English)](TUTORIAL.md) · [آموزش تصویری قدم‌به‌قدم (فارسی)](TUTORIAL.fa.md)

**Helper functions:** [Visual guide (English)](HELPERS.md) · [تمام توابع کمکی، آموزش تصویری (فارسی)](HELPERS.fa.md)

[Official project identity and attribution](BRAND.md) · [Software license](SOFTWARE-LICENSE.md)

## A familiar plotting API, more informative charts.

Read actual values, label important points, identify verified source outliers, and compare features without rebuilding the same notebook boilerplate. Native Seaborn, Matplotlib, and Plotly objects stay native.

```shell
python -m pip install -U farinam-lab
```

```python
import seaborn as sns
import farinam_lab as fl
nemodar = sns.barplot(data=df, x="region", y="sales")
nemodar.fl.setup()
```

[Quickstart](QUICKSTART.md) · [15 recipes](COOKBOOK.md) · [Interactive bridge](interactive-bridge.md) · [Start in 120 seconds](guides/120-seconds.md) · [آموزش فارسی](guides/120-seconds.fa.md) · [Native gallery](guides/native-gallery.md) · [All examples](gallery/index.md)

![Four views of revenue](images/gallery_overview.png)

## Learn by the question you need to answer

| Goal | Start |
|---|---|
| Rank and compare | [Native Top / Bottom and Hue selection](guides/analysis-workflows.md) |
| Track change | [Line plots](gallery/sns-lineplot.md) |
| Understand distributions | [Histogram](gallery/control-density.md) |
| Review outliers and IDs | [One-command register and review](guides/analysis-workflows.md) |
| Compare features | [Panel grids](gallery/control-panels.md) |
| Explore relationships | [Correlation matrix](guides/analysis-workflows.md) · [Scatter](gallery/sns-scatterplot.md) |
| Create interactive views | [Plotly](gallery/px-line.md) |

## Reference

[Native accessor and grids](reference/native-accessor.md) · [Legacy chart controls](reference/controls.md) · [Exact public API](reference/functions.md) · [Supported charts and limits](CHART_SUPPORT.md)

Farinam Lab runs locally, with no automatic data uploads. Semantic labels mean what the plotted geometry or verified source data supports; in crowded figures, a mark may be omitted rather than forced into overlapping text.
