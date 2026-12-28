# Farinam Lab

**New in 0.7.0:** [Hands-on tutorial (English)](docs/guides/analysis-workflows.md) · [آموزش عملی فارسی](docs/guides/analysis-workflows.fa.md) · [Executable notebook](examples/analysis-workflows.ipynb).


> This is the public documentation and example repository for Farinam Lab. From v0.5.0, the implementation is distributed as proprietary free-use binary wheels. The use of the tool and the sharing of user-created outputs are free, including commercial client work.


**From exploratory plots to publication-ready insights — one native chart at a time.**

**[Download and install from PyPI](https://pypi.org/project/farinam-lab/) · [Online documentation](https://farinamfoghi.github.io/farinam-lab-docs/)**

For the library itself, use PyPI (or the `pip` command below). This GitHub repository contains public documentation and examples, not the proprietary implementation.

**Start here:** [Visual Step-by-Step Tutorial (English)](docs/TUTORIAL.md) · [آموزش تصویری قدم‌به‌قدم (فارسی)](docs/TUTORIAL.fa.md)

**Helper functions:** [Visual guide (English)](docs/HELPERS.md) · [تمام توابع کمکی، آموزش تصویری (فارسی)](docs/HELPERS.fa.md)

[Official project identity and attribution](docs/BRAND.md)

[![PyPI](https://img.shields.io/pypi/v/farinam-lab)](https://pypi.org/project/farinam-lab/)
[![Python](https://img.shields.io/pypi/pyversions/farinam-lab)](https://pypi.org/project/farinam-lab/)
[![Software license](https://img.shields.io/badge/license-Farinam%20Lab%20Free--Use-blue)](docs/SOFTWARE-LICENSE.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/quickstart.ipynb)

Keep your existing Seaborn, Matplotlib, Pandas and Plotly workflow. Import once, draw normally, then call `chart.fl.setup()`. Static charts stay native. Interactive conversion is opt-in.

![Identical sample data: native Seaborn versus Farinam Lab annotations and typography](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/hero_before_after.png)


## Correlation and outlier review (0.7.0)

```python
import farinam_lab as fl
import seaborn as sns

g = sns.heatmap(df.corr(numeric_only=True))
g.fl.setup(mask_upper=True)

# Review source observations without changing the dataset.
g = sns.boxplot(data=df, x="Location", y="Temperature")
g.fl.setup(outliers="add")
fl.outliers()
```

[Correlation and outlier guide](docs/RELEASE_0.6.0.md) · [Executable notebook](examples/correlation-outliers.ipynb)

## Install

```bash
python -m pip install farinam-lab
# Upgrade an existing environment to the latest compatible stable release:
python -m pip install -U farinam-lab
# Optional interactive, statistical tests and Persian/Arabic shaping:
python -m pip install -U "farinam-lab[plotly,stats,rtl]"
```

Supported CPython 3.10–3.14. In a notebook use `%pip install -U farinam-lab`, then restart the kernel if the package was previously imported. The distribution is `farinam-lab`; the Python import is `farinam_lab`. Use a supported CPython 3.10–3.14 environment and upgrade with `python -m pip install -U farinam-lab`. Historical releases have their original license; do not pin retired versions from PyPI.

## Try it in three steps

Run this synthetic, reproducible dataset once (no external downloads):

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import farinam_lab as fl

rng = np.random.default_rng(42)
df = pd.DataFrame({
    "region": np.repeat(["North", "South", "East", "West"], 30),
    "channel": np.tile(np.repeat(["Online", "Retail"], 15), 4),
    "revenue": np.round(rng.normal(np.repeat([62000, 43000, 55000, 72000], 30), 6500)),
})
df["id"] = [f"O-{i:03d}" for i in range(len(df))]
df.loc[0, "revenue"] = 110000
```

### 1 · Start with a native chart

```python
ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(data=df, id_col="id", unit="$", title="auto")
plt.show()
```

The box shows verified source observations, whisker statistics and outliers. IDs are only displayed if they can be matched to the provided source data.

### 2 · Customize what matters

```python
ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup(
    color={"West": "#14866D"},
    show_marker={"West": "{name}: {value}"},
    unit="$", y_lim="zero", sort="desc",
    horiz_line={"Target": 60000, "Typical range": (42000, 54000)},
    title="Revenue by region", subtitle="Mean order value",
)
plt.show()
```

### 3 · Make it interactive
Install the Plotly extra first. This example preserves the categorical axis and the rendered confidence band.

```python
ax = sns.lineplot(data=df, x="region", y="revenue")
fig = ax.fl.setup(unit="$", interactive=True, title="auto")
fig  # rich display in Jupyter or Colab; use fig.show() in scripts
```

![Bar, trend, box and distribution gallery](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/gallery_overview.png)


## What you can do

- **Explain values:** automatic marks, explicit highlights and templates; bounded annotation placement.
- **Add context:** benchmark lines, date events, ranges, compact units and readable titles.
- **Trace outliers:** source IDs and counts when the actual plotted subset is verified.
- **Compose dashboards:** one-based grids and named mosaics; figure titles, shared legends and export.
- **Switch presentation:** light/dark themes, clean/story/eda/paper presets, RTL support.
- **Explore interactively:** convert supported rendered geometry to Plotly, preserving values and using WebGL for sufficiently large scatter charts.

![Dark mosaic with masked heatmap, bar and time series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/mosaic_dark_dashboard.png)

![Static browser-rendered Plotly preview of interactive scatter and box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/interactive_bridge_preview.png)


The PNG is a static preview. Try real hover and zoom in the [interactive notebook](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/interactive_demo.ipynb).

## Choose the right tool

| Workflow | Best fit |
|---|---|
| Raw Matplotlib/Seaborn | Full control over your marks, custom geometry and bespoke design |
| adjustText | Reposition existing Matplotlib text labels |
| Matplotlib-to-Plotly conversion | Translate supported rendered geometry to an interactive representation |
| Farinam Lab | Apply chart-aware marks, source-aware reports, styling and optional Plotly conversion to native objects |

No converter handles every artist. Violin, polar, 3D and dendrogram geometry are not supported by the interactive bridge. Native static plotting remains available. Plotly label layout is not identical to Matplotlib, and source facts cannot be reconstructed if they are absent.

## Learn

- [Quickstart · English](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/QUICKSTART.md) · [فارسی](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/QUICKSTART.fa.md)
- [Complete API](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/API.md) · [15 recipes](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/COOKBOOK.md)
- [Interactive bridge and limits](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/interactive-bridge.md)
- [Native chart gallery](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/guides/native-gallery.md)
- [Quickstart notebook](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/quickstart.ipynb) · [Interactive notebook](https://colab.research.google.com/github/farinamfoghi/farinam-lab-docs/blob/main/examples/interactive_demo.ipynb)
- [Release notes](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/docs/RELEASE_0.7.0.md) · [Issues](https://github.com/farinamfoghi/farinam-lab-docs/issues)

Farinam Lab v0.5.0+ is distributed under the [Proprietary Free-Use License](docs/SOFTWARE-LICENSE.md); bundled font assets use OFL-1.1. Prior MIT rights remain unchanged. Built by Farinam Foghi.

## Intelligent Top/Bottom ranking

```python
g = sns.barplot(data=df, x="Location", y="Temperature", hue="Crop")
g.fl.setup(hue_include=["Rice", "Coffee"], top=5, top_labels=3)
```

[Ranking and direct outlier commands](docs/RELEASE_0.7.0.md) · [Executable example](examples/intelligent-ranking.ipynb)

![Native median barplot](docs/images/intelligent-ranking/median-before.png)
![Selected median barplot](docs/images/intelligent-ranking/median-after.png)
