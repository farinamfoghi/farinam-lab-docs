# Quickstart

[Rank bars within each year](RELEASE_0.8.3.md) or [try two plots in one cell](RELEASE_0.8.2.md) or [choose a chart and set a palette](guides/v080-preview.md). Use a fresh kernel after an upgrade.

> **Version 0.7.0:** [0.7.0 hands-on analysis workflows](guides/analysis-workflows.md) — correlation heatmaps, native ranking, hue selection and the no-widget outlier registry.


Learn the native accessor in six progressively richer steps.

```bash
python -m pip install -U "farinam-lab[plotly,stats,rtl]==0.8.3"
```

## 1. Install and draw

Install once in the active environment. The ordinary import registers the accessor without applying a global theme. Run the dataset block first; each following chapter uses it.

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
ax.fl.setup()
plt.show()
```

## 2. Customize marks and context

A single color applies to data artists; a list cycles colors; a mapping highlights verified names and mutes other groups. Use a scalar, list or dictionary for markers and references.

```python
ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup(color={"West": "seagreen"}, show_marker=["max", "min"],
            y_marker={"max": "green"}, horiz_line={"Target": 60000},
            unit="$", y_lim="zero")
plt.show()
```

## 3. Units, scale, fonts and themes

Units follow the metric axis, including distribution data. Set axis-specific units when needed. Session settings are reversible.

```python
with fl.style(theme="dark", preset="story"):
    ax = sns.histplot(data=df, x="revenue", bins=12)
    ax.fl.setup(data=df, unit="$", vert_line="median", title="auto",
                decimals=1, theme="dark")
    plt.show()
```

## 4. Grids and export

Panel indices start at 1. Configure selected panels before the parent; the parent keeps their settings. Named mosaics such as AB / CC use named panels.

```python
months = pd.date_range("2026-01-01", periods=10, freq="MS")
trend = pd.DataFrame({
    "month": np.tile(months, 2),
    "channel": np.repeat(["Online", "Retail"], len(months)),
    "revenue": np.r_[np.linspace(48000, 79000, 10), np.linspace(39000, 55000, 10)] + rng.normal(0, 1800, 20),
})
g = fl.grid(1, 2, size=(12, 4))
sns.barplot(data=df, x="region", y="revenue", errorbar=None, ax=g(1, 1))
sns.lineplot(data=trend, x="month", y="revenue", hue="channel", ax=g(1, 2))
g(1, 2).fl.setup(legend="direct", unit="$", size=None)
g.fl.setup(title="Revenue dashboard", subtitle="Synthetic orders and trend",
           source="Illustrative data", legend="shared")
g.fl.save("dashboard.png", theme="light")
plt.show()
```

## 5. Interactive conversion

Install the Plotly extra. interactive=True returns a Plotly Figure and closes the Matplotlib figure. to_plotly() keeps the native figure unless close_mpl=True.

```python
ax = sns.lineplot(data=df, x="region", y="revenue")
ax.fl.setup(unit="$", title="auto")
fig = ax.fl.to_plotly()
fig
```

## 6. Reports and analytical helpers

Verified IDs and counts depend on supplying matching source data. Use the report independently of display. Helpers accept explicit column names.

```python
ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(data=df, id_col="id", unit="$")
print(ax.fl.insights().to_markdown())
outliers = fl.flag_outliers(df, "revenue", group_col="region", id_col="id")
profile = fl.profile_data(df)
table = fl.style_table(profile, caption="Column audit")
plt.close("all")
pair = pd.DataFrame({"region": ["North", "South"], "before": [10, 20], "after": [14, 23]})
fl.dumbbell(pair, y="region", left="before", right="after")
plt.close("all")
fl.pareto(df, x="region", y="revenue", unit="$")
plt.close("all")
fl.show(df, x="revenue")
plt.show()
```

[API](API.md) · [Cookbook](COOKBOOK.md) · [Interactive guide](interactive-bridge.md)

## 7. New in 0.7.0

Use the native axis returned by Seaborn. Choose the appropriate setup control for each chart type.

```python
ax = sns.barplot(data=df, x="region", y="revenue")
ax.fl.setup(top=2)

ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(outliers="add", id_col="id")
fl.outliers()
```

[0.7.0 hands-on analysis workflows](guides/analysis-workflows.md)
