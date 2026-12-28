# Cookbook – 15 executable recipes

> **Version 0.7.0:** [0.7.0 hands-on analysis workflows](guides/analysis-workflows.md) — correlation heatmaps, native ranking, hue selection and the no-widget outlier registry.


Every recipe is self-contained and uses synthetic data. Install with `python -m pip install -U "farinam-lab[plotly,stats,rtl]"`.

## 1. Executive KPI bar

Highlight the highest-priority region and annotate the target.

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

## 2. Grouped bar differences

The delta compares rendered hue estimates, not matched rows.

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

ax = sns.barplot(data=df, x="region", y="revenue", hue="channel", errorbar=None)
ax.fl.setup(bar_color={"Online": "seagreen", "Retail": "steelblue"},
            diff=True, unit="$", legend="outside", size="wide")
plt.show()
```

## 3. Multi-series date trend

Focus the percentage change on one series; retain both endpoints.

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

months = pd.date_range("2026-01-01", periods=10, freq="MS")
trend = pd.DataFrame({
    "month": np.tile(months, 2),
    "channel": np.repeat(["Online", "Retail"], len(months)),
    "revenue": np.r_[np.linspace(48000, 79000, 10), np.linspace(39000, 55000, 10)] + rng.normal(0, 1800, 20),
})
ax = sns.lineplot(data=trend, x="month", y="revenue", hue="channel", errorbar=None)
ax.fl.setup(focus="Online", line_color={"Online": "teal"}, pct_change=True,
            legend="direct", unit="$", vert_line={"Launch": "2026-04-01",
            "Campaign": ("2026-05-01", "2026-06-01")})
plt.show()
```

## 4. A/B box with verified IDs

Use a two-group subset and preserve source identity. Statistical tests need SciPy.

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

ab = df[df["region"].isin(["North", "South"])].copy()
ax = sns.boxplot(data=ab, x="region", y="revenue")
fig = ax.fl.setup(data=ab, id_col="id", stats=True, box_stats="all",
                  unit="$", interactive=True, title="auto")
fig
```

## 5. Vertical and horizontal histograms

Currency belongs on the distribution axis; medians follow orientation.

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

g = fl.grid(1, 2, size=(11, 4))
sns.histplot(data=df, x="revenue", bins=12, ax=g(1, 1))
g(1, 1).fl.setup(data=df, unit="$", vert_line="median", size=None)
sns.histplot(data=df, y="revenue", bins=12, ax=g(1, 2))
g(1, 2).fl.setup(data=df, unit="$", horiz_line="median", size=None)
g.fl.setup(title="Order value distribution")
plt.show()
```

## 6. Masked heatmap

Hide the redundant upper triangle.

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

numeric = pd.DataFrame(rng.normal(size=(80, 4)), columns=list("ABCD"))
ax = sns.heatmap(numeric.corr(), vmin=-1, vmax=1, cmap="vlag")
ax.fl.setup(mask_upper=True, decimals=2, title="Correlation")
plt.show()
```

## 7. 10,000-point WebGL scatter

Numeric large scatter uses Scattergl; verify the representation.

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

large = pd.DataFrame({"x": rng.normal(size=10000), "y": rng.normal(size=10000)})
ax = sns.scatterplot(data=large, x="x", y="y", alpha=.35, s=12)
fig = ax.fl.setup(interactive=True, show_marker=False)
assert fig.data[0].type == "scattergl"
fig
```

## 8. Regression and dual units

Correlation summarizes association, not causation.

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

reg = pd.DataFrame({"visits": rng.integers(10, 100, 60)})
reg["revenue"] = 800 * reg["visits"] + rng.normal(0, 5000, len(reg))
ax = sns.regplot(data=reg, x="visits", y="revenue")
ax.fl.setup(stats=True, x_unit=" visits", y_unit="$", title="auto")
plt.show()
```

## 9. Positive and negative bars

Keep a real zero baseline, without imposing a positive-only limit.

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

profit = pd.DataFrame({"region": ["North", "South", "East", "West"],
                       "profit": [12000, -7000, 4000, -1800]})
ax = sns.barplot(data=profit, x="region", y="profit", errorbar=None)
ax.fl.setup(unit="$", color={"South": "firebrick"}, horiz_line=0)
plt.show()
```

## 10. 2×2 overview

One figure title; panel-level formatting is preserved.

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

months = pd.date_range("2026-01-01", periods=10, freq="MS")
trend = pd.DataFrame({
    "month": np.tile(months, 2),
    "channel": np.repeat(["Online", "Retail"], len(months)),
    "revenue": np.r_[np.linspace(48000, 79000, 10), np.linspace(39000, 55000, 10)] + rng.normal(0, 1800, 20),
})
g = fl.grid(2, 2, size=(11, 8))
sns.barplot(data=df, x="region", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.boxplot(data=df, x="channel", y="revenue", ax=g(2, 1))
sns.lineplot(data=trend, x="month", y="revenue", hue="channel", ax=g(2, 2))
g.fl.setup(title="Overview", unit="$", size=None)
plt.show()
```

## 11. Dark named mosaic and export

Use named panels and export a light variant without changing the displayed theme.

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

months = pd.date_range("2026-01-01", periods=10, freq="MS")
trend = pd.DataFrame({
    "month": np.tile(months, 2),
    "channel": np.repeat(["Online", "Retail"], len(months)),
    "revenue": np.r_[np.linspace(48000, 79000, 10), np.linspace(39000, 55000, 10)] + rng.normal(0, 1800, 20),
})
g = fl.grid("AB / CC", size=(12, 7))
sns.heatmap(pd.DataFrame(rng.normal(size=(80, 3))).corr(), ax=g("A"))
g("A").fl.setup(mask_upper=True, size=None)
sns.barplot(data=df, x="region", y="revenue", errorbar=None, ax=g("B"))
sns.lineplot(data=trend, x="month", y="revenue", hue="channel", ax=g("C"))
g.fl.setup(theme="dark", title="Revenue overview", source="Synthetic data")
g.fl.save("mosaic-light.png", theme="light")
plt.show()
```

## 12. Seaborn FacetGrid and JointGrid

Apply figure metadata once without changing facet labels.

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

facet = sns.relplot(data=df, x="revenue", y="revenue", col="channel")
facet.fl.setup(title="Revenue by channel", source="Synthetic data")
plt.close("all")
j = sns.jointplot(data=df, x="revenue", y="revenue", kind="scatter")
j.fl.setup(title="Joint distribution")
plt.show()
```

## 13. Pandas native plotting

The accessor works on the Matplotlib axes returned by Pandas.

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

ax = df.groupby("region")["revenue"].mean().plot.bar()
ax.fl.setup(unit="$", title="Mean revenue", sort=True)
plt.show()
```

## 14. Persian and RTL

Install RTL extras. Font selection depends on installed fonts.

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

ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", y_label="درآمد", unit="$", rtl=True)
plt.show()
```

## 15. Report as Markdown

Inspect verified analytical evidence before chart display.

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

ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(data=df, id_col="id", unit="$")
report = ax.fl.insights()
print(report.to_markdown())
from pathlib import Path
Path("chart-insights.md").write_text(report.to_markdown(), encoding="utf-8")
plt.show()
```
