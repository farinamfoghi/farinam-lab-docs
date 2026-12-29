# Farinam Lab

**Turn Seaborn & Matplotlib plots into decision-ready charts in one line.**

Keep your plotting code. Call `ax.fl.setup()` to add targets, rankings, correlation masks, outlier IDs, Persian/RTL labels, or Plotly interactivity.

[![PyPI](https://img.shields.io/pypi/v/farinam-lab)](https://pypi.org/project/farinam-lab/)
[![Python 3.10–3.14](https://img.shields.io/badge/Python-3.10--3.14-376dd4)](https://pypi.org/project/farinam-lab/)
[![Documentation](https://img.shields.io/badge/docs-Farinam%20Lab-0b162c)](https://farinamfoghi.github.io/farinam-lab-docs/)

![Before and after: only Electronics exceeds the $65,000 target](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/hero-target-before-after.png)

## 0.8 development preview

The 0.8.0rc4 preview shows notebook defaults, the Atelier palette, four decision charts and a visual chart advisor. The examples require 0.8.0rc4 or a compatible later version. The stable PyPI package is still 0.7.0.

[View charts](https://farinamfoghi.github.io/farinam-lab-docs/chart-catalog-v080.html) · [Try the advisor preview](https://farinamfoghi.github.io/farinam-lab-docs/hint-v080.html) · [Read the guide](docs/guides/v080-preview.md) · [View the notebook](examples/v080.ipynb)

## Install

```bash
pip install -U farinam-lab
```

For optional Plotly interactivity, statistical overlays and Persian/Arabic text shaping:

```bash
pip install -U "farinam-lab[plotly,stats,rtl]"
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
- [Chart gallery](https://farinamfoghi.github.io/farinam-lab-docs/gallery/) · [Supported charts and limits](https://farinamfoghi.github.io/farinam-lab-docs/CHART_SUPPORT/) · [0.7.0 release notes](https://farinamfoghi.github.io/farinam-lab-docs/RELEASE_0.7.0/) · [Report an issue](https://github.com/farinamfoghi/farinam-lab-docs/issues)

## License

This public repository contains documentation, examples and notebooks; those materials are MIT-licensed unless otherwise noted. The Farinam Lab software from version 0.5.0 is distributed under the [Proprietary Free-Use License](https://farinamfoghi.github.io/farinam-lab-docs/SOFTWARE-LICENSE/), including free personal, educational, research and commercial use of official unmodified wheels. Previously granted MIT rights remain intact. Fonts retain their separate licenses.

Farinam Lab runs locally; it does not automatically transmit your data. Copyright © 2026 Farinam Foghi.
