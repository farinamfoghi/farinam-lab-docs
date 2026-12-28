# Farinam Lab · Visual step-by-step tutorial

> **Version 0.7.0:** [0.7.0 hands-on analysis workflows](guides/analysis-workflows.md) — correlation heatmaps, native ranking, hue selection and the no-widget outlier registry.


Start with a normal chart. Change one thing, see the real result, then move on. Follow the 28 primary images first; expand the small examples to see every named mode and input form. Verified against 0.4.2.

**Install:** run `python -m pip install -U "farinam-lab[plotly,stats,rtl]"` in a terminal. In a notebook, use `%pip` and restart the kernel if needed. Run each example in its own cell. In a script, call `plt.show()` and `plt.close()` after each chart. Repeated setup replaces the previous accessor settings, so combine options you want to keep.

[فارسی](TUTORIAL.fa.md) · [API](API.md)

BEFORE shows the chart before the named change. AFTER shows the result. Every chart comes from executing the shown code.

## 1. Why Farinam Lab? The 10-second comparison

### Run once: your practice data

All examples use these made-up orders. Run this cell once; the image shows the actual first rows.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import farinam_lab as fl

rng = np.random.default_rng(42)
categories = ["Home", "Electronics", "Toys", "Clothing"]
df = pd.DataFrame({
    "category": np.repeat(categories, 30),
    "revenue": np.round(rng.normal(np.repeat([61000, 80000, 30000, 48000], 30), 4200)),
    "order_id": [f"ORD-{i:03d}" for i in range(120)],
})
df.loc[30, "revenue"] = 136000
df["visits"] = (df["revenue"] / 900 + rng.normal(0, 9, len(df))).round(1)
pair = pd.DataFrame({"category": categories, "2025": [54000, 70000, 32000, 45000],
                     "2026": [61000, 82600, 30000, 49000]})
grouped = pair.melt("category", var_name="year", value_name="revenue")
dates = pd.date_range("2026-01-01", periods=12, freq="MS")
trend = pd.DataFrame({"date": np.tile(dates, 2),
    "region": np.repeat(["North", "South"], 12),
    "sales_k": np.r_[[48, 51, 56, 53, 60, 65, 69, 67, 74, 79, 81, 87],
                    [32, 34, 36, 39, 38, 42, 44, 46, 45, 50, 54, 57]]})
ab = df[df["category"].isin(["Electronics", "Home"])].copy()
corr = df[["revenue", "visits"]].assign(cost=df["revenue"]*.7 + rng.normal(0, 5000, len(df))).corr()
s = df.groupby("category")["revenue"].mean()
df.head()
```

![Run once: your practice data](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/00_sample_data.png)

### Step 0 · Plain Seaborn

The bars are correct, but there are no value labels or compact units. This is the starting point.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![Step 0 · Plain Seaborn](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/01_raw_seaborn.png)

<details markdown="1">
<summary>See the full manual Matplotlib code</summary>


### The manual alternative (45 lines)

This is one real, manually tuned alternative for these four bars: sorting, color, currency, mean, typography and fixed label offsets. It is not a universal collision algorithm.

```python
from matplotlib.ticker import FuncFormatter
means = df.groupby("category")["revenue"].mean()
means = means.sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
colors = ["#237c64"] + ["#8996a1"] * (len(means) - 1)
bars = ax.bar(means.index, means.values, color=colors, width=.72)
fig.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")
ax.set_axisbelow(True)
ax.grid(axis="y", color="#e2e8ee", linewidth=.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#aab7c4")
ax.spines["bottom"].set_color("#aab7c4")
ax.spines["left"].set_linewidth(.8)
ax.spines["bottom"].set_linewidth(.8)
ax.tick_params(axis="both", colors="#536576", labelsize=10, length=0)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v/1000:,.0f}K"))
ax.set_ylim(0, means.max() * 1.24)
ax.set_xlabel("Category", fontsize=11, color="#142637")
ax.set_ylabel("Revenue", fontsize=11, color="#142637")
ax.set_title("Mean revenue by category", loc="left",
             fontsize=15, fontweight="bold", color="#142637", pad=18)
mean = means.mean()
ax.axhline(mean, color="#a74422", linestyle="--", linewidth=1)
ax.annotate(f"Mean: ${mean/1000:.1f}K", (.98, mean),
            xycoords=ax.get_yaxis_transform(), xytext=(-3, 5),
            textcoords="offset points", ha="right", fontsize=9,
            color="#a74422", bbox=dict(fc="white", ec="none", pad=2))
for tick in ax.get_xticklabels():
    tick.set_rotation(25)
    tick.set_ha("right")
for bar in bars:
    value = bar.get_height()
    center = bar.get_x() + bar.get_width() / 2
    # This offset is hand-tuned for these four bars.
    offset = 13 if abs(value-mean) < 4000 else 5
    ax.annotate(f"${value/1000:.1f}K", (center, value),
                xytext=(0, offset), textcoords="offset points",
                ha="center", va="bottom", color="#142637", fontsize=9)
fig.text(.1, .02, "Illustrative data", color="#536576", fontsize=9)
fig.subplots_adjust(left=.14, right=.95, top=.86, bottom=.22)
fig.canvas.draw()
# Inspect this specific image and adjust offsets again if labels collide.
# Unlike an automatic layout engine, these fixed offsets are not general.
fig
```

![The manual alternative (45 lines)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/01_manual_matplotlib.png)

</details>

### Step 1 · One line, no arguments

The default improves spacing, typography, spines and labels. Font discovery prefers an installed modern family, including bundled Farinam Sans; units, sort and mean are opt-in.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Step 1 · One line, no arguments](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/02_zero_arg_magic.png)

## 2. Colors

### One color

Every bar uses the same teal.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="teal")
```

![One color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/03_color_single.png)

### Spotlight a few categories

Use exact category names. Other bars are muted, not deleted.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color={"Electronics": "green", "Toys": "red"})
```

![Spotlight a few categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/04_color_dict.png)

**Curated colors:** `red`, `green`, `blue`, `orange`, `purple`, `teal`, `gold`, `pink`, `grey` (alias `gray`), `good` / `up`, `bad` / `down`, `warn`, plus `#HEX` and valid Matplotlib color strings.

<details markdown="1">
<summary>All additional color/palette forms</summary>


### A color list

Colors cycle through categories.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color=["teal", "gold", "purple", "pink"])
```

![A color list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_list.png)

### Any HEX color

Use a color from your brand.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="#4667A5")
```

![Any HEX color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_hex.png)

### Generic color

Use color when you do not need an artist-specific option.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color="green")
```

![Generic color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic.png)

### Palette name

A named palette supplies a set of colors.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(palette="Set2")
```

![Palette name](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_palette.png)

### Palette list

A custom list can be a palette too.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(palette=["teal", "gold", "purple", "pink"])
```

![Palette list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/palette_list.png)

### Opacity

0 is transparent, 1 is opaque.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(alpha=.45)
```

![Opacity](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_alpha.png)

### Grouped bars: color by year

The dictionary keys are year values from the hue column, not category names.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
ax.fl.setup(bar_color={"2025": "grey", "2026": "green"})
```

![Grouped bars: color by year](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_hue_only.png)

</details>

### Add the year-over-year difference

Only diff=True is new. Electronics is 18% higher (82,600 versus 70,000); the calculation uses plotted estimates.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
ax.fl.setup(bar_color={"2025": "grey", "2026": "green"}, diff=True)
```

![Add the year-over-year difference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/05_color_hue.png)

<details markdown="1">
<summary>All additional color/palette forms</summary>


### Generic color list

Give one color per category.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color=["teal","gold","purple","pink"])
```

![Generic color list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic_list.png)

### Generic color mapping

Choose named categories.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color={"Electronics":"green","Toys":"red"})
```

![Generic color mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic_dict.png)

</details>

## 3. Smart markers

### Hide all automatic markers

False hides labels but leaves plotted values intact.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=False)
```

![Hide all automatic markers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/06_marker_none.png)

### Label only these categories

Give a list of exact names.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=["Electronics", "Toys"])
```

![Label only these categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/07_marker_list.png)

### Write your own callout

The braces are a normal string, never an f-string. Share is based on the displayed nonnegative bars, not raw records.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics": "Top: {value} ({pct})", "Toys": "Low: {value}"})
```

![Write your own callout](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/08_marker_template.png)

**Template fields:** use only fields verified for the rendered chart; unavailable fields raise an error.

| Field | Meaning | Example chart types |
|---|---|---|
| `{name}` | Group name | bar, box, line |
| `{value}` | Value of that point | bar, box, line |
| `{max} / {min}` | Rendered group extrema | bar, line, point |
| `{mean} / {median}` | Mean / median of rendered group values | bar, line, point |
| `{pct}` | Share of nonnegative displayed bars | bar, count |
| `{delta}` | Last minus first series value | line, point |
| `{n}` | Number of rendered points, not necessarily source rows | line, point, scatter |
| `{x} / {y}` | Rendered coordinates; categorical x can be numeric | supported marks |

<details markdown="1">
<summary>All marker selectors, structural marks, templates and budgets</summary>


### Explicit all

Same as the default.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="all")
```

![Explicit all](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_all.png)

### Boolean True

An alias for all.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=True)
```

![Boolean True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_true.png)

### String none

An alias for False.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="none")
```

![String none](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_none_string.png)

### One category name

Only that category.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="Electronics")
```

![One category name](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_name.png)

### Maximum

Choose the highest displayed value.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="max")
```

![Maximum](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_max.png)

### Minimum

Choose the lowest displayed value.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="min")
```

![Minimum](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_min.png)

### Mix reason selectors

Mix reason names in a list.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=["max", "min"])
```

![Mix reason selectors](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_extrema.png)

### Value reason

Select available Value marks.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="value")
```

![Value reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_value.png)

### Callable template

A function receives a dictionary of verified raw values, unlike formatted string templates.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics": lambda p: f"USD {p['value']:,.0f}"})
```

![Callable template](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_callable.png)

### Limit the number of labels

At most two automatic labels are placed.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(max_labels=2)
```

![Limit the number of labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget.png)

### Zero budget

A zero budget removes automatic labels.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(max_labels=0)
```

![Zero budget](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget_zero.png)

### Outliers

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="outliers", data=ab, id_col="order_id")
```

![Outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_outliers.png)

### Median

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="median", data=ab, id_col="order_id")
```

![Median](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_median.png)

### First quartile

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="q1", data=ab, id_col="order_id")
```

![First quartile](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_q1.png)

### Third quartile

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="q3", data=ab, id_col="order_id")
```

![Third quartile](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_q3.png)

### Lower whisker

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="lower whisker", data=ab, id_col="order_id")
```

![Lower whisker](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_lower_whisker.png)

### Upper whisker

Choose this structural box mark; source IDs require verified data.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="upper whisker", data=ab, id_col="order_id")
```

![Upper whisker](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_upper_whisker.png)

### Histogram peak

Peak is meaningful on a distribution.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(show_marker="peak")
```

![Histogram peak](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_peak.png)

### Start point

Choose a line endpoint.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(show_marker="start")
```

![Start point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_start.png)

### End point

Choose a line endpoint.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(show_marker="end")
```

![End point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_end.png)

### Template fields on a line

A summary-only {max} template selects one peak. Delta and n come from verified rendered points.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North": "Peak {max}, Δ {delta}, n={n}"})
```

![Template fields on a line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_line_template.png)

</details>

### Color the maximum and minimum

Explicit markers replace default marks at the same point.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker={"max": "green", "min": "red"})
```

![Color the maximum and minimum](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/09_ymarker_dict.png)

<details markdown="1">
<summary>Every x_marker / y_marker input form</summary>


### Y marker: one reason

Select one y extremum.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker="max")
```

![Y marker: one reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_scalar.png)

### Y marker: list

Select two extrema.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker=["min", "max"])
```

![Y marker: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_list.png)

### X marker: name

Match a real x category.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker="Toys")
```

![X marker: name](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_name.png)

### X marker: list

Match two category labels.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker=["Home", "Toys"])
```

![X marker: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_list.png)

### X marker: colored dictionary

Give each selected point its own color.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker={"Toys": "red", "Electronics": "good"})
```

![X marker: colored dictionary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_dict.png)

### X marker: numeric coordinate

On a categorical Matplotlib axis the second tick is at x=1; normally prefer its name.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker=1)
```

![X marker: numeric coordinate](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_coordinate.png)

### Y marker: exact number

Select a plotted y coordinate, not an arbitrary reference.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker=65)
```

![Y marker: exact number](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_number.png)

### X marker: date string

A date string matches a real plotted datetime.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker="2026-06-01")
```

![X marker: date string](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_date.png)

### X marker: date list

Select two dates.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker=["2026-06-01", "2026-10-01"])
```

![X marker: date list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_dates.png)

### X marker: date dictionary

Specify the event point and color.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker={"2026-06-01": "purple"})
```

![X marker: date dictionary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_date_dict.png)

</details>

<details markdown="1">
<summary>All marker selectors, structural marks, templates and budgets</summary>


### Marker mode: Automatic

Choose how much detail to prioritize on the line.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="auto")
```

![Marker mode: Automatic](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_auto.png)

### Marker mode: Focus

Choose how much detail to prioritize on the line.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="focus")
```

![Marker mode: Focus](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_focus.png)

### Marker mode: Detail

Choose how much detail to prioritize on the line.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="detail")
```

![Marker mode: Detail](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_detail.png)

### Tuple of names

A tuple works just like a list of names.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=("Electronics","Toys"))
```

![Tuple of names](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_tuple.png)

### Name and actual value

Use the category name and its actual value.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics":"{name}: {value}"})
```

![Name and actual value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_name.png)

### Minimum in a template

A summary-only minimum selects just the low point.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Low: {min}"})
```

![Minimum in a template](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_min.png)

### Series mean

The peak anchors the text; the mean describes the rendered series.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Peak {max}; avg {mean}"})
```

![Series mean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_mean.png)

### Series median

The lowest point anchors the label; median describes the series.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Low {min}; median {median}"})
```

![Series median](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_median.png)

### Rendered x and y

The x coordinate of a categorical bar is its native tick position.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics":"x={x}, y={y}"})
```

![Rendered x and y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_xy.png)

</details>

<details markdown="1">
<summary>Every x_marker / y_marker input form</summary>


### X endpoints

Choose the earliest and latest rendered x coordinates.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker=["min","max"])
```

![X endpoints](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_extrema.png)

### X maximum

Choose the rightmost date.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker="max")
```

![X maximum](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_max.png)

### Y numeric list

Match actual plotted values.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker=[48,87])
```

![Y numeric list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_numeric_list.png)

### Y numeric mapping

Give matched coordinates their own colors.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker={48:"red",87:"green"})
```

![Y numeric mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_numeric_dict.png)

</details>

<details markdown="1">
<summary>All marker selectors, structural marks, templates and budgets</summary>


### Automatic label budget

None allows the preset's automatic budget.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(max_labels=None)
```

![Automatic label budget](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget_auto.png)

</details>

<details markdown="1">
<summary>Every x_marker / y_marker input form</summary>


### Y category on horizontal bar

On a horizontal bar the category is on Y.

```python
ax = sns.barplot(data=df, y="category", x="revenue", errorbar=None)
ax.fl.setup(y_marker="Toys")
```

![Y category on horizontal bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_horizontal_name.png)

</details>

## 4. Reference lines, spans and notes

### Mark the mean

The mean is computed from the rendered bar estimates. The currency unit is already set in Before.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$", horiz_line="mean")
```

![Mark the mean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/10_ref_mean.png)

### Name multiple lines

Add a target and a computed average, using the same dollar unit.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$", horiz_line={"Target": 65000, "Avg": "mean"})
```

![Name multiple lines](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/11_ref_dict.png)

### Shade an interval

A two-item tuple is an interval; a list is a set of separate lines.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line={"Normal Range": (40000, 65000)})
```

![Shade an interval](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/12_ref_hspan.png)

### Mark a date and a campaign window

The dictionary combines a real date and a tuple of dates. String dates use the native datetime axis.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line={"Launch": "2026-06-01", "Promo": ("2026-08-01", "2026-10-01")})
```

![Mark a date and a campaign window](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/13_ref_date_span.png)

### Point to a change

The note is at (date, value); the line here is in thousands.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(note={"Campaign started": ("2026-06-01", 65)})
```

![Point to a change](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/14_note.png)

<details markdown="1">
<summary>Every reference and note input form</summary>


### One fixed number

A fixed benchmark.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=65000)
```

![One fixed number](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_number.png)

### Median

Median of plotted values.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line="median")
```

![Median](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_median.png)

### Multiple lines as a list

Separate horizontal lines.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=[40000, 65000])
```

![Multiple lines as a list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_list.png)

### Unnamed span

A shaded band, no custom name.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=(40000, 65000))
```

![Unnamed span](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_tuple.png)

### Plain footnote

A brief note inside the chart.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(note="Excludes refunds")
```

![Plain footnote](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_notestring.png)

### Vertical number

A numeric reference on the data axis.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=65000)
```

![Vertical number](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_number.png)

### Vertical mean

Mean of the verified source distribution.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line="mean", data=df)
```

![Vertical mean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_mean.png)

### Vertical median

Median on the distribution axis.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line="median", data=df)
```

![Vertical median](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_median.png)

### Vertical list

Two separate vertical references.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=[40000, 65000])
```

![Vertical list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_list.png)

### Vertical span

One shaded interval.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=(40000, 65000))
```

![Vertical span](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_tuple.png)

### Named numeric references

A named line and a verified median.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line={"Target": 65000, "Median": "median"}, data=df)
```

![Named numeric references](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_dict.png)

### One date

A single event date.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line="2026-06-01")
```

![One date](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date.png)

### Date list

Two event lines.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line=["2026-04-01", "2026-09-01"])
```

![Date list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date_list.png)

### Date interval

One time window.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line=("2026-08-01", "2026-10-01"))
```

![Date interval](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date_tuple.png)

</details>

## 5. Titles, units, scales, themes and fonts

### Automatic title

A verified chart-specific headline.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto")
```

![Automatic title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_auto.png)

### Add dollars

Only the unit changed.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$")
```

![Add dollars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_unit.png)

### Sort the bars

The same bars are reordered, not recalculated.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$", sort=True)
```

![Sort the bars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_sort.png)

### Finish with a source

Only source is new. The preceding three mini-steps explain each other setting.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$", sort=True, source="ERP 2026")
```

![Finish with a source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/15_story_title_unit.png)

### Start a value axis at zero

On a line, zero changes how much of the full scale you see.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_lim="zero")
```

![Start a value axis at zero](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/16_scales_limits.png)

### Switch to dark

The chart and its marks adapt to dark paper.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="dark")
```

![Switch to dark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/17_dark_mode.png)

### Write Persian titles and categories

With the RTL extra installed, letters are shaped automatically. The raw reference may look disconnected; the enhanced panel uses the actual RTL feature.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", y_label="درآمد", rtl=True)
```

![Write Persian titles and categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/18_persian_rtl.png)

<details markdown="1">
<summary>Every title, sort, display and unit option</summary>


### Write your own title

Replace the headline.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="Mean revenue by category")
```

![Write your own title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_text.png)

### Boolean automatic title

Same as auto.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title=True)
```

![Boolean automatic title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_true.png)

### Custom subtitle

One short supporting line.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(subtitle="Values are category means")
```

![Custom subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_text.png)

### Automatic subtitle

A summary derived from the chart.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(subtitle=True)
```

![Automatic subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_auto.png)

### No auto subtitle

Keep the auto title, hide its subtitle.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", subtitle=False)
```

![No auto subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_off.png)

### Horizontal axis label

Rename only the axis, not the source column.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_label="Product category")
```

![Horizontal axis label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xlabel.png)

### Vertical axis label

Rename the vertical axis.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_label="Average revenue")
```

![Vertical axis label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ylabel.png)

### Sort ascending

Smallest first.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort="asc")
```

![Sort ascending](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_asc.png)

### Sort descending

Largest first; same order as True.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort="desc")
```

![Sort descending](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_desc.png)

### Preserve original order

No reordering.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort=False)
```

![Preserve original order](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_off.png)

### One decimal place

Set precision (0 to 12).

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(decimals=1)
```

![One decimal place](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/decimals.png)

### Rotate ticks

Give a degree angle.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x=30)
```

![Rotate ticks](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate.png)

### Automatic tick rotation

The library decides from available space.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x="auto")
```

![Automatic tick rotation](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate_auto.png)

### Keep native tick rotation

No forced rotation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x=None)
```

![Keep native tick rotation](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate_none.png)

### Choose an installed family

This bundled face is registered lazily. Use the actual installed family name.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(font="Farinam Sans")
```

![Choose an installed family](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/font.png)

### Font size

A positive font size.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(font_size=12)
```

![Font size](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/font_size.png)

### Bar shares

Shares are of displayed positive values.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(pct=True)
```

![Bar shares](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/bar_pct.png)

### Explicit bar kind

Only override when inference is ambiguous.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(kind="bar")
```

![Explicit bar kind](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/bar_kind.png)

</details>

<details markdown="1">
<summary>Axis scales, units, limits and directions</summary>


### Number abbreviation: "auto"

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact="auto")
```

![Number abbreviation: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_auto.png)

### Number abbreviation: True

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact=True)
```

![Number abbreviation: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_true.png)

### Number abbreviation: False

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact=False)
```

![Number abbreviation: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_false.png)

### Reverse x: True

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_x=True)
```

![Reverse x: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_x_true.png)

### Reverse x: False

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_x=False)
```

![Reverse x: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_x_false.png)

### Reverse y: True

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_y=True)
```

![Reverse y: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_y_true.png)

### Reverse y: False

Compare the tick and value presentation.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_y=False)
```

![Reverse y: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_y_false.png)

### Unit: currency

A suffix/prefix changes formatting, not the data or its scale.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
```

![Unit: currency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_currency.png)

### Unit: percent

A suffix/prefix changes formatting, not the data or its scale.

```python
ax = sns.barplot(x=["A", "B", "C"], y=[25, 50, 75], errorbar=None)
ax.fl.setup(unit="%")
```

![Unit: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_percent.png)

### Unit: physical unit

A suffix/prefix changes formatting, not the data or its scale.

```python
ax = sns.barplot(x=["A", "B", "C"], y=[25, 50, 75], errorbar=None)
ax.fl.setup(unit="kg")
```

![Unit: physical unit](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_physical_unit.png)

### X scale: linear

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="linear")
```

![X scale: linear](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_linear.png)

### X scale: log

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="log")
```

![X scale: log](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_log.png)

### X scale: symlog

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="symlog")
```

![X scale: symlog](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_symlog.png)

### Y scale: linear

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="linear")
```

![Y scale: linear](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_linear.png)

### Y scale: log

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="log")
```

![Y scale: log](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_log.png)

### Y scale: symlog

A log scale needs positive values; symlog can include zero and signed values.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="symlog")
```

![Y scale: symlog](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_symlog.png)

### X explicit limits

A pair gives the lower and upper display limit, without changing source rows.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_lim=(20, 170))
```

![X explicit limits](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_lim_tuple.png)

### Y explicit limits

A pair gives the lower and upper display limit, without changing source rows.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_lim=(20, 100))
```

![Y explicit limits](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_lim_tuple.png)

### Zero on x

Anchor the numeric horizontal axis.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_lim="zero")
```

![Zero on x](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_lim_zero.png)

### X-specific unit

Visiting counts stay distinct from revenue.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_unit="visits")
```

![X-specific unit](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_unit.png)

### Y-specific unit

Only the vertical axis uses dollars.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(y_unit="$")
```

![Y-specific unit](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_unit.png)

</details>

<details markdown="1">
<summary>Every named appearance mode and size</summary>


### Spines: clean

Axis frame visibility changes.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="clean")
```

![Spines: clean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_clean.png)

### Spines: all

Axis frame visibility changes.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="all")
```

![Spines: all](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_all.png)

### Spines: none

Axis frame visibility changes.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="none")
```

![Spines: none](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_none.png)

### Grid: "x"

Set the direction of gridlines or disable them.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="x")
```

![Grid: "x"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_x.png)

### Grid: "y"

Set the direction of gridlines or disable them.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="y")
```

![Grid: "y"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_y.png)

### Grid: "both"

Set the direction of gridlines or disable them.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="both")
```

![Grid: "both"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_both.png)

### Grid: True

Set the direction of gridlines or disable them.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=True)
```

![Grid: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_true.png)

### Grid: False

Set the direction of gridlines or disable them.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=False)
```

![Grid: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_false.png)

### Theme: auto

Auto uses the environment hint; light explicitly chooses white paper.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="auto")
```

![Theme: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/theme_auto.png)

### Theme: light

Auto uses the environment hint; light explicitly chooses white paper.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="light")
```

![Theme: light](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/theme_light.png)

### Preset: clean

Balanced default.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="clean")
```

![Preset: clean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_clean.png)

### Preset: story

Focus and fewer labels.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="story")
```

![Preset: story](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_story.png)

### Preset: eda

Higher label budget.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="eda")
```

![Preset: eda](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_eda.png)

### Preset: paper

Compact typography for paper.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="paper")
```

![Preset: paper](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_paper.png)

### Size: "auto"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="auto")
```

![Size: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_auto.png)

### Size: None

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size=None)
```

![Size: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_none.png)

### Size: "small"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="small")
```

![Size: "small"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_small.png)

### Size: "medium"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="medium")
```

![Size: "medium"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_medium.png)

### Size: "wide"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="wide")
```

![Size: "wide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_wide.png)

### Size: "tall"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="tall")
```

![Size: "tall"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_tall.png)

### Size: "square"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="square")
```

![Size: "square"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_square.png)

### Size: "slide"

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="slide")
```

![Size: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_slide.png)

### Size: (9, 5)

Named sizes specify proportions; None preserves native size; a tuple is inches.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size=(9, 5))
```

![Size: (9, 5)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_tuple.png)

### RTL: "auto"

Auto detects RTL text; False disables shaping. Install the rtl extra.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", rtl="auto")
```

![RTL: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rtl_auto.png)

### RTL: False

Auto detects RTL text; False disables shaping. Install the rtl extra.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", rtl=False)
```

![RTL: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rtl_false.png)

</details>

<details markdown="1">
<summary>Every title, sort, display and unit option</summary>


### Disable the session title

False suppresses the generated headline when the session enables it.

```python
fl.use(title="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title=False)
```

![Disable the session title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_false.png)

</details>

<details markdown="1">
<summary>Every named appearance mode and size</summary>


### Preserve native spines

None leaves the original spine geometry.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines=None)
```

![Preserve native spines](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_native.png)

### Preserve native grid

None preserves the native grid settings.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=None)
```

![Preserve native grid](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_native.png)

</details>

## 6. Every core chart family

### Direct labels on each line

Direct labels remove the box legend. Before explicitly retains the legend.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="direct")
```

![Direct labels on each line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/19_lineplot_direct.png)

### Read the boxplot

Whiskers, quartiles, median and outliers are marked automatically. The next steps bind actual source rows.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup()
```

![Read the boxplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/20_boxplot_full.png)

### Histogram: currency is on the data axis

The median reference is vertical and the frequency remains a count. Before already has a title and currency.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto", unit="$", vert_line="median", data=df)
```

![Histogram: currency is on the data axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/21_histogram.png)

### Add regression statistics

Only stats is new. Correlation is association, not causation.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(stats=True, x_unit="visits", y_unit="$")
```

![Add regression statistics](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/22_regplot_stats.png)

### Keep one half of a correlation matrix

Mask the redundant upper triangle. Contrast text uses the actual cell colors.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
ax.fl.setup(mask_upper=True)
```

![Keep one half of a correlation matrix](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/23_heatmap_mask.png)

### Pandas plots are native too

A Pandas Matplotlib plot returns an Axes with the same accessor.

```python
ax = s.plot(kind="bar")
ax.fl.setup(title="auto", unit="$")
```

![Pandas plots are native too](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/24_pandas_mpl.png)

<details markdown="1">
<summary>Every line, focus and legend form</summary>


### One line color

All data lines share one color.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color="teal")
```

![One line color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_single.png)

### Line color list

Cycle hues in series order.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color=["blue", "orange"])
```

![Line color list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_list.png)

### Highlight one line

The other line is muted.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color={"North": "blue"})
```

![Highlight one line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_dict.png)

### Focus one group

Use the real series name.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus="North")
```

![Focus one group](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_name.png)

### Focus several groups

List several real names.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus=["North", "South"])
```

![Focus several groups](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_list.png)

### Focus with chosen colors

Map names to colors.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus={"North": "green", "South": "orange"})
```

![Focus with chosen colors](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_mapping.png)

### Start-to-end percentage change

North is already highlighted; only pct_change is new. Change uses actual endpoints.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="direct", line_color={"North": "blue"}, pct_change=True)
```

![Start-to-end percentage change](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_pct_change.png)

### Legend: "auto"

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="auto")
```

![Legend: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_auto.png)

### Legend: True

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=True)
```

![Legend: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_true.png)

### Legend: False

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=False)
```

![Legend: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_false.png)

### Legend: None

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=None)
```

![Legend: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_none.png)

### Legend: "top"

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="top")
```

![Legend: "top"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_top.png)

### Legend: "outside"

Auto selects direct labels for eligible lines; None leaves native legend behavior.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="outside")
```

![Legend: "outside"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_outside.png)

</details>

<details markdown="1">
<summary>Every boxplot, whisker, count and source form</summary>


### Bind matching source data

Supply the plotted subset. Matching is verified against the rendered box.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab)
```

![Bind matching source data](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_bind.png)

### Use actual order IDs

Only id_col is new. The source outlier is ORD-030, not the chart coordinate.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
```

![Use actual order IDs](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_id.png)

### Group comparison

stats=True needs SciPy and verified source data. The test compares these two groups.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(stats=True, data=ab, id_col="order_id", unit="$")
```

![Group comparison](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_test.png)

### Box stats: "all"

All includes all structural marks; median retains median and outliers; False disables box marks.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats="all")
```

![Box stats: "all"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_all.png)

### Box stats: "median"

All includes all structural marks; median retains median and outliers; False disables box marks.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats="median")
```

![Box stats: "median"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_median.png)

### Box stats: False

All includes all structural marks; median retains median and outliers; False disables box marks.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats=False)
```

![Box stats: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_false.png)

### Show n: "auto"

Counts use the verified data binding.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n="auto")
```

![Show n: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_auto.png)

### Show n: True

Counts use the verified data binding.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n=True)
```

![Show n: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_true.png)

### Show n: False

Counts use the verified data binding.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n=False)
```

![Show n: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_false.png)

### Explicit source columns

Match the native plot exactly. Useful when displayed axis labels were renamed.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, x="category", y="revenue", id_col="order_id")
```

![Explicit source columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_source_xy.png)

### Match the whisker rule

The native boxplot and accessor must use the same whisker rule. Here both use the 5th/95th percentiles.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", whis=(5, 95), width=.52)
ax.fl.setup(data=ab, id_col="order_id", whis=(5, 95))
```

![Match the whisker rule](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_whis.png)

### Numeric whisker rule

Set an IQR multiplier on both calls. 1.5 is the usual default.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", whis=2, width=.52)
ax.fl.setup(data=ab, whis=2)
```

![Numeric whisker rule](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_whis_numeric.png)

### Box color: single color

Map the available box groups, or set one color.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color="teal")
```

![Box color: single color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_single.png)

### Box color: list

Map the available box groups, or set one color.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color=["teal", "gold"])
```

![Box color: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_list.png)

### Box color: dictionary

Map the available box groups, or set one color.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color={"Electronics": "green"})
```

![Box color: dictionary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_dict.png)

### Horizontal boxplot

The metric unit follows the horizontal axis.

```python
ax = sns.boxplot(data=ab, y="category", x="revenue", width=.52)
ax.fl.setup(unit="$", data=ab, id_col="order_id")
```

![Horizontal boxplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_horizontal.png)

</details>

<details markdown="1">
<summary>More chart families and point colors</summary>


### Histogram auto title

The title describes the peak interval.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto")
```

![Histogram auto title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_title.png)

### Histogram currency

The bar heights are counts, not dollars.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto", unit="$")
```

![Histogram currency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_unit.png)

### Horizontal histogram

Use a horizontal mean or median when the data axis is y.

```python
ax = sns.histplot(data=df, y="revenue", bins=12)
ax.fl.setup(unit="$", horiz_line="median", data=df)
```

![Horizontal histogram](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_horizontal.png)

### Scatter

Native scatter marks actual point geometry.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup()
```

![Scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/scatter.png)

### Point color: single

Use hue group names for the dictionary.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color="teal")
```

![Point color: single](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_single.png)

### Point color: list

Use hue group names for the dictionary.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color=["teal", "gold"])
```

![Point color: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_list.png)

### Point color: dict

Use hue group names for the dictionary.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color={"Home": "green"})
```

![Point color: dict](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_dict.png)

### Bind a hue column

Explicit source binding can identify point groups.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(data=df, x="visits", y="revenue", hue="category")
```

![Bind a hue column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/source_hue.png)

### Countplot

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.countplot(data=df, x="category")
ax.fl.setup()
```

![Countplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_count.png)

### Pointplot

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Pointplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_point.png)

### KDE density

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.kdeplot(data=df, x="revenue")
ax.fl.setup(unit="$", vert_line="median", data=df)
```

![KDE density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_kde.png)

### ECDF cumulative distribution

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.ecdfplot(data=df, x="revenue")
ax.fl.setup(unit="$")
```

![ECDF cumulative distribution](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_ecdf.png)

### Stripplot

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
ax.fl.setup()
```

![Stripplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_strip.png)

### Swarmplot

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.swarmplot(data=ab, x="category", y="revenue", size=3)
ax.fl.setup()
```

![Swarmplot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_swarm.png)

### Violinplot · static

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.violinplot(data=ab, x="category", y="revenue")
ax.fl.setup(data=ab)
```

![Violinplot · static](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_violin.png)

### Horizontal bar

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = sns.barplot(data=df, y="category", x="revenue", errorbar=None)
ax.fl.setup(unit="$")
```

![Horizontal bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_horizontal_bar.png)

### Raw Matplotlib bars

The same accessor works after native plotting. Interactive support varies by geometry.

```python
ax = plt.gca()
ax.bar(s.index, s.values)
ax.fl.setup(unit="$")
```

![Raw Matplotlib bars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_raw_mpl.png)

### Kind override: count

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.countplot(data=df, x="category")
ax.fl.setup(kind="count")
```

![Kind override: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_count.png)

### Kind override: hist

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(kind="hist")
```

![Kind override: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_hist.png)

### Kind override: line

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(kind="line")
```

![Kind override: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_line.png)

### Kind override: point

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
ax.fl.setup(kind="point")
```

![Kind override: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_point.png)

### Kind override: scatter

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(kind="scatter")
```

![Kind override: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_scatter.png)

### Kind override: box

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(kind="box")
```

![Kind override: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_box.png)

### Kind override: heatmap

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
ax.fl.setup(kind="heatmap")
```

![Kind override: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_heatmap.png)

### Kind override: density

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.kdeplot(data=df, x="revenue")
ax.fl.setup(kind="density")
```

![Kind override: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_density.png)

### Kind override: ecdf

Use kind only when automatic detection is ambiguous; it must match the artists.

```python
ax = sns.ecdfplot(data=df, x="revenue")
ax.fl.setup(kind="ecdf")
```

![Kind override: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_ecdf.png)

### Kind: categorical

Explicitly classify the categorical scatter artists.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
ax.fl.setup(kind="categorical")
```

![Kind: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_categorical.png)

### Kind: violin

Use only for an actual violin geometry.

```python
ax = sns.violinplot(data=ab, x="category", y="revenue")
ax.fl.setup(kind="violin")
```

![Kind: violin](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_violin.png)

</details>

## 7. Dashboards and exports

<details markdown="1">
<summary>All grid addressing, sharing, and export forms</summary>


### Three panels, one empty slot

Rows and columns start at 1. Notice the fourth empty axes before setup.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
```

![Three panels, one empty slot](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_addresses.png)

</details>

### Finish the 2×2 dashboard

The parent title and source appear once; hide_empty defaults to True.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(title="Q4 Dashboard", source="ERP 2026")
```

![Finish the 2×2 dashboard](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/25_grid_2x2.png)

### Two small charts + one wide chart

AB / CC maps two top panels and a full-width bottom panel. The same layout is switched to dark.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
g.fl.setup(title="Executive Mosaic", theme="dark")
```

![Two small charts + one wide chart](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/26_mosaic_dark.png)

### Export a light slide from dark

The saved PNG is the actual light export; the displayed figure remains dark.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
g.fl.setup(title="Executive Mosaic", theme="dark")
g.fl.save("slide.png", preset="slide", theme="light")
```

![Export a light slide from dark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/27_exported_light_slide.png)

<details markdown="1">
<summary>All grid addressing, sharing, and export forms</summary>


### Three panels by index

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(3)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1))
g.fl.setup()
```

![Three panels by index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_one.png)

### Positional row/column

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(2, 2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(2, 1))
g.fl.setup()
```

![Positional row/column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_positional.png)

### Keyword coordinates

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(rows=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(row=1, col=2))
g.fl.setup()
```

![Keyword coordinates](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_keywords.png)

### Singular grid aliases

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(row=2, col=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 2))
g.fl.setup()
```

![Singular grid aliases](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_singular.png)

### Shared x axis

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(1, 2, share_x=True)
sns.histplot(data=df, x="revenue", ax=g(1, 1))
sns.histplot(data=ab, x="revenue", ax=g(1, 2))
g.fl.setup()
```

![Shared x axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_share_x.png)

### Shared y axis

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(1, 2, share_y=True)
sns.histplot(data=df, x="revenue", ax=g(1, 1))
sns.histplot(data=ab, x="revenue", ax=g(1, 2))
g.fl.setup()
```

![Shared y axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_share_y.png)

### Explicit grid size

Use the shown addressing form; empty axes hide by default.

```python
g = fl.grid(1, 2, size=(10, 4))
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
g.fl.setup()
```

![Explicit grid size](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_size.png)

### Keep empty panels

Set hide_empty=False when you want to reserve space.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(hide_empty=False)
```

![Keep empty panels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_show_empty.png)

### One shared legend

Collect both legends at figure level.

```python
g = fl.grid(1, 2)
sns.barplot(data=grouped, x="category", y="revenue", hue="year", ax=g(1, 1))
sns.barplot(data=grouped, x="category", y="revenue", hue="year", ax=g(1, 2))
g.fl.setup(title="Two views", legend="shared")
```

![One shared legend](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_shared_legend.png)

### Figure-level subtitle

A subtitle applies once to the whole dashboard.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(title="Dashboard", subtitle="Three views of the same data")
```

![Figure-level subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_subtitle.png)

### Shared panel defaults

The extra argument becomes a default for the panels that have not been individually configured.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(max_labels=2)
```

![Shared panel defaults](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_panel_defaults.png)

### Export with fl.save

Use the native Figure; specify DPI for raster output. The accessor save is a convenience.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="light", dpi=180)
```

![Export with fl.save](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_function.png)

### Export preset: None

None preserves the figure dimensions; named presets change the saved aspect ratio.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset=None)
```

![Export preset: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_none.png)

### Export preset: "slide"

None preserves the figure dimensions; named presets change the saved aspect ratio.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="slide")
```

![Export preset: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_slide.png)

### Export preset: "paper"

None preserves the figure dimensions; named presets change the saved aspect ratio.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="paper")
```

![Export preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_paper.png)

### Export preset: "social"

None preserves the figure dimensions; named presets change the saved aspect ratio.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="social")
```

![Export preset: "social"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_social.png)

### Export theme: current

Changing the exported appearance does not alter the live plot.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", theme="current")
```

![Export theme: current](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_theme_current.png)

### Export theme: dark

Changing the exported appearance does not alter the live plot.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", theme="dark")
```

![Export theme: dark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_theme_dark.png)

</details>

## 8. Interactive Plotly

### Same plot, interactive result

interactive=True is the only new switch. The picture is a genuine Plotly render; run the cell to hover and zoom.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fig = ax.fl.setup(title="auto", unit="$", bar_color={"Electronics": "green"}, interactive=True)
fig
```

![Same plot, interactive result](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/28_interactive_preview.png)

<details markdown="1">
<summary>More interactive forms</summary>


### Verified outlier IDs in hover

Bind the exact source subset and ID. Static images cannot demonstrate live hover; in the returned figure, hover on the marked outlier.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fig = ax.fl.setup(data=ab, id_col="order_id", unit="$", interactive=True)
fig
```

![Verified outlier IDs in hover](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_box.png)

### Convert a mosaic

A grid supports the same opt-in conversion. Unsupported geometry raises an explicit error.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
fig = g.fl.setup(title="Executive Mosaic", interactive=True)
fig
```

![Convert a mosaic](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_grid.png)

### 10,000 points with Scattergl

The returned trace is Scattergl. Actual frame rate depends on hardware and browser; no FPS guarantee.

```python
large = np.random.default_rng(42).normal(size=(10000, 2))
ax = sns.scatterplot(x=large[:, 0], y=large[:, 1], alpha=.3, s=12)
fig = ax.fl.setup(show_marker=False, interactive=True)
fig
```

![10,000 points with Scattergl](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_webgl.png)

### Keep the original Matplotlib figure

Use to_plotly() after native setup. close_mpl defaults to False; the explicit True mode closes only after conversion.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
fig = ax.fl.to_plotly()
fig
```

![Keep the original Matplotlib figure](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_keep_mpl.png)

### Close native figure on conversion

The native figure is closed after a successful conversion.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
fig = ax.fl.to_plotly(close_mpl=True)
fig
```

![Close native figure on conversion](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_close_mpl.png)

</details>

## 9. Reports, tables and helpers

**[Full visual helper tutorial, parameter by parameter](HELPERS.md)**

### Read the chart as Markdown

Actual Markdown printed from the plotted bars, not a fabricated summary.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
print(ax.fl.insights().to_markdown())
```

![Read the chart as Markdown](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_insights.png)

<details>
<summary>Actual copyable Markdown output</summary>
<pre># Chart insights

## bar
- Displayed values: 4; min: 29573.2; max: 82044.5; mean: 54888
- Max: 82,044.533 (visible)
- Min: 29,573.2 (visible)
- 61,070.6 (visible)
- 46,863.6 (visible)
</pre>
</details>

### Box summary

The actual report object has summary and outliers tables.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
report = ax.fl.report()
report.summary
```

![Box summary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_box.png)

### Box outlier IDs

The complete verified table includes original row IDs.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
report = ax.fl.report()
report.outliers
```

![Box outlier IDs](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_box_outliers.png)

### Profile every column

See types, missing values and available summaries from the source.

```python
fl.profile_data(df)
```

![Profile every column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/profile.png)

### Flag grouped IQR outliers

Use independent IQR fences for each category, with IDs.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col="order_id")
```

![Flag grouped IQR outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/outlier_helper.png)

### Flag overall outliers

Omit group_col for one fence across the whole DataFrame.

```python
fl.flag_outliers(df, "revenue", id_col="order_id", whis=1.5)
```

![Flag overall outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/outlier_ungrouped.png)

### Format a small table

The output is a real Pandas Styler rendered from group means; source data is not changed.

```python
fl.style_table(s.to_frame(), caption="Mean revenue", fmt={"revenue": "${:,.0f}"}, bar_cols=["revenue"])
```

![Format a small table](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/styled_table.png)

### Compare two years

One line joins the two actual values per category.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="$")
```

![Compare two years](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/dumbbell.png)

### Rank and cumulative share

Sums revenue and shows its cumulative share; the metric must be nonnegative.

```python
fl.pareto(df, x="category", y="revenue", unit="$")
```

![Rank and cumulative share](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/pareto.png)

### Pareto by count

Omit y to count records instead of summing a metric.

```python
fl.pareto(df, x="category")
```

![Pareto by count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/pareto_count.png)

### Let fl.show choose a chart

With no columns it makes a bounded overview of the DataFrame.

```python
fl.show(df)
```

![Let fl.show choose a chart](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show.png)

### One feature

A numeric feature selects a distribution.

```python
fl.show(df, x="revenue")
```

![One feature](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_one.png)

### Two features

Two numeric features select scatter.

```python
fl.show(df, x="visits", y="revenue")
```

![Two features](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_two.png)

### Feature list

A list on one axis creates a feature grid.

```python
fl.show(df, x=["revenue", "visits"])
```

![Feature list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_list.png)

<details markdown="1">
<summary>Session and reset controls</summary>


### Session defaults

Set defaults explicitly for future charts; reset with fl.reset().

```python
fl.use(theme="dark")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session defaults](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_use.png)

### Temporary theme

The context manager restores settings when it exits.

```python
with fl.style(theme="dark"):
    ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
    ax.fl.setup()
```

![Temporary theme](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_style.png)

### Undo session defaults

fl.reset() restores the session defaults; ax.fl.reset() restores only the chart presentation.

```python
fl.use(theme="dark")
fl.reset()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Undo session defaults](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_reset.png)

### Undo chart enhancement

The native plot remains; accessor-owned changes are undone.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="green")
ax.fl.reset()
```

![Undo chart enhancement](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_reset.png)

</details>

<details markdown="1">
<summary>Compatibility: every legacy wrapper control</summary>


### Top two

Remaining categories become Other.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=2)
```

![Top two](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top.png)

### Bottom two

A negative top keeps the lowest categories.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=-2)
```

![Bottom two](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_bottom.png)

### Top alias

Use top or top_n, not both.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top_n=2)
```

![Top alias](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top_n.png)

### Keep a low-ranked category

Focus keeps Toys outside Other.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=2, focus="Toys")
```

![Keep a low-ranked category](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top_focus.png)

### Reference number

The facade accepts numeric targets.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref=65000)
```

![Reference number](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_number.png)

### Reference mean

Mean of displayed estimates.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref="mean")
```

![Reference mean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_mean.png)

### Reference median

Median of displayed estimates.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref="median")
```

![Reference median](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_median.png)

### Named reference dict

Give references names.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref={"Target":65000,"Avg":"mean"})
```

![Named reference dict](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_dict.png)

### Hide highlights

Keep the native data artists without semantic marks.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, highlights=False)
```

![Hide highlights](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_highlights.png)

### Direct labels: "auto"

This is the 0.3-style wrapper option, not an accessor parameter.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels="auto")
```

![Direct labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_auto.png)

### Direct labels: True

This is the 0.3-style wrapper option, not an accessor parameter.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels=True)
```

![Direct labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_true.png)

### Direct labels: False

This is the 0.3-style wrapper option, not an accessor parameter.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels=False)
```

![Direct labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_false.png)

### Multiple categorical features

An explicit list of column names creates separate panels.

```python
fl.sns.barplot(data=df, x=["category", "order_id"], y="revenue", top=3, errorbar=None)
```

![Multiple categorical features](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_x_list.png)

### Multiple numeric features

Each metric gets a separate axis.

```python
fl.sns.barplot(data=df, x="category", y=["revenue","visits"], errorbar=None)
```

![Multiple numeric features](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_y_list.png)

### Date and span

The facade uses ref for event dates and named periods.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, ref={"Launch":"2026-06-01","Promo":("2026-08-01","2026-10-01")})
```

![Date and span](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_date_refs.png)

### Polish an existing axis

The compatibility helper works directly on native artists.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="bar", unit="$")
```

![Polish an existing axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_polish.png)

### Matplotlib facade

The wrapper returns native Matplotlib objects.

```python
fl.plt.bar(s.index, s.values)
```

![Matplotlib facade](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_plt.png)

</details>

<details markdown="1">
<summary>Session and reset controls</summary>


### Label bars directly

Use the helper on real native data.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax)
```

![Label bars directly](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_labels.png)

### Style an existing axis

Use the helper on real native data.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=True)
```

![Style an existing axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_style.png)

### Add a numeric benchmark

Use the helper on real native data.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, axis="y", label="Target")
```

![Add a numeric benchmark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_reference.png)

### Select semantic points

Use the helper on real native data.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, kind="line")
```

![Select semantic points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_annotate.png)

### Create native axes

Use the helper on real native data.

```python
fig, axes = fl.make_grid(1, 2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=axes[0])
sns.histplot(data=df,x="revenue",ax=axes[1])
```

![Create native axes](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_make_grid.png)

### Make a pair grid

Use the helper on real native data.

```python
fl.clean_pairplot(ab, vars=["visits","revenue"], hue="category", corner=True, height=2.7)
```

![Make a pair grid](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_pairplot.png)

### Read actual mark states

Inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup()
ax.figure.canvas.draw()
fl.get_marks(ax)
```

![Read actual mark states](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_marks.png)

### All semantic candidates

Inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup()
fl.get_chart_report(ax)
```

![All semantic candidates](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_chart_report.png)

### Independent box statistics

Inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", "category", id_col="order_id").summary
```

![Independent box statistics](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_box_report.png)

### Independent outliers

Inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", "category", id_col="order_id").outliers
```

![Independent outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_box_report_outliers.png)

### Important points: line

The function returns selected actual points and their reasons.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="line")])
```

![Important points: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_line.png)

### Important points: scatter

The function returns selected actual points and their reasons.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="scatter")])
```

![Important points: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_scatter.png)

### Important points: bar

The function returns selected actual points and their reasons.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="bar")])
```

![Important points: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_bar.png)

### Important points: density

The function returns selected actual points and their reasons.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="density")])
```

![Important points: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_density.png)

### Important points: hist

The function returns selected actual points and their reasons.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="hist")])
```

![Important points: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_hist.png)

### Compact formatting

Formatting changes text, not the underlying number.

```python
print(fl.format_number(65432))
print(fl.human_fmt(65432))
```

![Compact formatting](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_format_default.png)

### Custom numeric format

A format specification controls precision and commas.

```python
print(fl.format_number(65432.5, ",.1f"))
```

![Custom numeric format](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_format_custom.png)

### Suggested dimensions

Suggested dimensions are in inches.

```python
print(fl.content_size("bar", x_categories=10, x_label_chars=15))
```

![Suggested dimensions](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_layout_inspect.png)

### Session preset: "clean"

Set this once for future enhanced charts.

```python
fl.use(preset="clean")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_clean.png)

### Session preset: "story"

Set this once for future enhanced charts.

```python
fl.use(preset="story")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_story.png)

### Session preset: "eda"

Set this once for future enhanced charts.

```python
fl.use(preset="eda")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_eda.png)

### Session preset: "paper"

Set this once for future enhanced charts.

```python
fl.use(preset="paper")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_paper.png)

### Session title: "auto"

Set this once for future enhanced charts.

```python
fl.use(title="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_auto.png)

### Session title: "Sales by category"

Set this once for future enhanced charts.

```python
fl.use(title="Sales by category")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session title: "Sales by category"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_sales_by_category.png)

### Session title: True

Set this once for future enhanced charts.

```python
fl.use(title=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_true.png)

### Session title: False

Set this once for future enhanced charts.

```python
fl.use(title=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_false.png)

### Session direct_labels: "auto"

Set this once for future enhanced charts.

```python
fl.use(direct_labels="auto")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_auto.png)

### Session direct_labels: True

Set this once for future enhanced charts.

```python
fl.use(direct_labels=True)
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_true.png)

### Session direct_labels: False

Set this once for future enhanced charts.

```python
fl.use(direct_labels=False)
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![Session direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_false.png)

### Session source: "ERP 2026"

Set this once for future enhanced charts.

```python
fl.use(source="ERP 2026")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_source_erp_2026.png)

### Session unit: "$"

Set this once for future enhanced charts.

```python
fl.use(unit="$")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_unit_usd.png)

### Session font: "Farinam Sans"

Set this once for future enhanced charts.

```python
fl.use(font="Farinam Sans")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Session font: "Farinam Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_font_farinam_sans.png)

### Session dpi

Print the actual selected session option. Notebook display controls depend on the frontend.

```python
config=fl.use(dpi=180)
print(config.dpi)
```

![Session dpi](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_dpi.png)

### Session pandas_options

Print the actual selected session option. Notebook display controls depend on the frontend.

```python
config=fl.use(pandas_options=False)
print(config.pandas_options)
```

![Session pandas_options](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_pandas_options.png)

### Session dual_svg

Print the actual selected session option. Notebook display controls depend on the frontend.

```python
config=fl.use(dual_svg=True)
print(config.dual_svg)
```

![Session dual_svg](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_dual_svg.png)

</details>

## 10. One-page cheat sheet

Quick reference after completing the visual steps. For numerical ranges and validation, see the [API table](API.md).

| Job | Options |
|---|---|
| Marks | `show_marker`, `marker_mode`, `max_labels`, `box_stats`, `x_marker`, `y_marker` |
| Colors | `color`, `bar_color`, `line_color`, `point_color`, `box_color`, `palette`, `alpha`, `focus` |
| References | `horiz_line`, `vert_line`, `note` |
| Axis / format | `x_lim`, `y_lim`, `x_scale`, `y_scale`, `invert_x`, `invert_y`, `unit`, `x_unit`, `y_unit`, `compact`, `decimals`, `rotate_x` |
| Text | `title`, `subtitle`, `source`, `x_label`, `y_label` |
| Appearance | `size`, `theme`, `preset`, `legend`, `spines`, `grid`, `font_size`, `font`, `rtl` |
| Analysis | `stats`, `pct`, `pct_change`, `diff`, `sort`, `mask_upper`, `show_n` |
| Source binding | `data`, `id_col`, `x`, `y`, `hue`, `whis`, `kind` |
| Conversion | `interactive` |

**Grid:** `fl.grid(3)`, `fl.grid(2, 2)`, `fl.grid(rows=2, cols=2)`, `fl.grid("AB / CC")` · `g(1)`, `g(1, 2)`, `g(row=1, col=2)`, `g("A")`

**Reports/export:** `ax.fl.insights().to_markdown()` · `ax.fl.report()` · `g.fl.save("slide.png", theme="light")` · `ax.fl.to_plotly()`

**Printable landscape card**

![Farinam Lab cheat sheet](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/cheat_sheet.png)

[Full parameter reference](API.md) · [More recipes](COOKBOOK.md) · [Interactive limitations](interactive-bridge.md) · [All chart families and helpers](gallery/index.md) · [Every public function signature](reference/functions.md)
