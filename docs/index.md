---
hide:
  - navigation
  - toc
---

# Farinam Lab

## Turn Seaborn & Matplotlib plots into decision-ready charts in one line.

Keep your plotting code. Call `ax.fl.setup()` to add targets, rankings, correlation masks, outlier IDs, Persian/RTL labels, or Plotly interactivity.

[Install from PyPI](https://pypi.org/project/farinam-lab/){ .md-button .md-button--primary }
[Official product page](https://reasonandresult.com/research-and-tools/farinam-lab/){ .md-button }

> **0.8 visual preview** · [Chart gallery](chart-catalog-v080.html) · [Visual advisor](hint-v080.html) · [Guide](guides/v080-preview.md) · [Notebook](downloads/v080.ipynb)
>
> These examples use 0.8.0rc4. The installation below provides the stable release, 0.7.0.

![Before and after: only Electronics exceeds the $65,000 target](images/hero-target-before-after.png)

```bash
pip install -U farinam-lab
```

```python
import seaborn as sns
import farinam_lab as fl
ax = sns.barplot(x=["Home", "Electronics", "Toys", "Sports"],
                 y=[48000, 81000, 29000, 58000], color="#4274da")
ax.fl.setup(unit="$", horiz_line={"Target": 65000})
```

<div class="grid cards" markdown>

- **[Quickstart](QUICKSTART.md)**

    Install, annotate your first chart, and build a dashboard.

- **[Practical workflows](guides/analysis-workflows.md)**

    Rank categories and hue groups, mask correlations, and review outliers.

- **[API reference](reference/native-accessor.md)**

    Find supported options, signatures, methods and limitations.

</div>

[راهنمای فارسی](QUICKSTART.fa.md) · [آموزش عملی فارسی](guides/analysis-workflows.fa.md) · [Visual tutorial](TUTORIAL.md) · [Chart gallery](gallery/index.md) · [0.7.0 release notes](RELEASE_0.7.0.md)

For optional capabilities, install:

```bash
pip install -U "farinam-lab[plotly,stats,rtl]"
```

Farinam Lab runs locally with no automatic data uploads. Static charts stay native and interactive conversion is opt-in. See the [software license](SOFTWARE-LICENSE.md) and [supported charts and limits](CHART_SUPPORT.md).
