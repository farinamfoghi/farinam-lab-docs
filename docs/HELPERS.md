# Helper functions — visual parameter guide

> **Version 0.7.0:** [0.7.0 hands-on analysis workflows](guides/analysis-workflows.md) — correlation heatmaps, native ranking, hue selection and the no-widget outlier registry.


Each example changes or isolates one Farinam Lab argument or supported input form. The original examples use 0.4.2. The two examples for `fl.at` use 0.8.1. For tabular/text results the image is the actual returned data or printed value; Plotly and Styler examples use their own browser renderer. Run the practice-data cell first. Examples are independent: reset session and layout options between cells when needed.

Coverage includes public helper signatures, their Farinam-specific named modes and accepted meaningful input forms. Arbitrary numeric values, color names and format strings are represented by examples, not an infinite enumeration. Native **kwargs forwarded to Seaborn/Matplotlib/Plotly follow those libraries' APIs; the core tutorial already teaches Farinam's chart-control options.

[Main tutorial](TUTORIAL.md) · [فارسی](HELPERS.fa.md)

## Practice data (run once)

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

![Sample data](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/00_sample_data.png)

## Function index

[fl.at](#flat) · [style_table](#style_table) · [dumbbell](#dumbbell) · [pareto](#pareto) · [flag_outliers](#flag_outliers) · [profile_data](#profile_data) · [boxplot_report](#boxplot_report) · [get_boxplot_report](#get_boxplot_report) · [BoxplotReport](#boxplotreport) · [important_points](#important_points) · [Point](#point) · [Mark](#mark) · [format_number](#format_number) · [human_fmt](#human_fmt) · [PALETTE](#palette) · [label_bars](#label_bars) · [style_ax](#style_ax) · [add_refline](#add_refline) · [annotate](#annotate) · [get_marks](#get_marks) · [get_chart_report](#get_chart_report) · [insights](#insights) · [InsightReport](#insightreport) · [configure_layout](#configure_layout) · [LayoutPolicy](#layoutpolicy) · [get_layout_policy](#get_layout_policy) · [reset_layout_policy](#reset_layout_policy) · [content_size](#content_size) · [make_grid](#make_grid) · [share_legend](#share_legend) · [clean_pairplot](#clean_pairplot) · [show](#show) · [polish](#polish) · [use](#use) · [style](#style) · [setup_notebook](#setup_notebook) · [reset](#reset) · [reset_notebook](#reset_notebook) · [grid](#grid) · [save](#save) · [mark_plotly](#mark_plotly) · [get_plotly_report](#get_plotly_report)

<a id="style_table"></a>
## `fl.style_table`

`style_table(df, caption=None, fmt=None, bar_cols=None, hide_index=False)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>df · 3 examples</summary>


### DataFrame input

A table of category averages.

```python
fl.style_table(s.to_frame().reset_index())
```

![DataFrame input](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_frame.png)

### Series input

A Series is converted to a one-column table.

```python
fl.style_table(s)
```

![Series input](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_series.png)

### Missing values

A missing numeric value is shown as a dash.

```python
fl.style_table(pd.DataFrame({"name":["A","B"], "value":[35.2, np.nan]}))
```

![Missing values](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_missing.png)

</details>

<details markdown="1">
<summary>caption · 1 examples</summary>


### Caption

The source values are unchanged.

```python
fl.style_table(s.to_frame().reset_index(), caption="Average revenue")
```

![Caption](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_caption_text.png)

</details>

<details markdown="1">
<summary>fmt · 3 examples</summary>


### Format string per column

Use a dictionary mapping each column to a format string.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"revenue": "{:,.0f} USD"})
```

![Format string per column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_string.png)

### Callable format

The callable receives each value; the underlying DataFrame is unchanged.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"revenue": lambda v: f"{v/1000:.1f}K"})
```

![Callable format](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_callable.png)

### Format more than one column

Each selected column gets a different format.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"category": str.upper, "revenue": "{:,.0f}"})
```

![Format more than one column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_multiple.png)

</details>

<details markdown="1">
<summary>bar_cols · 3 examples</summary>


### In-cell bars

Select numeric columns by name.

```python
fl.style_table(s.to_frame().reset_index(), bar_cols=["revenue"])
```

![In-cell bars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_one.png)

### Multiple bar columns

Each listed numeric column is styled.

```python
fl.style_table(pair, bar_cols=["2025", "2026"])
```

![Multiple bar columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_multiple.png)

### No in-cell bars

None leaves ordinary cells.

```python
fl.style_table(s.to_frame().reset_index(), bar_cols=None)
```

![No in-cell bars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_none.png)

</details>

<details markdown="1">
<summary>hide_index · 2 examples</summary>


### Hide row index

Only the visual index disappears.

```python
fl.style_table(s.to_frame().reset_index(), hide_index=True)
```

![Hide row index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_hide_index_true.png)

### Keep row index

The row index stays visible.

```python
fl.style_table(s.to_frame().reset_index(), hide_index=False)
```

![Keep row index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_hide_index_false.png)

</details>

<a id="dumbbell"></a>
## `fl.dumbbell`

`dumbbell(data: pandas.core.frame.DataFrame, y: str, left: str, right: str, *, sort: bool = True, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>data · 1 examples</summary>


### Source DataFrame

Use named columns from a DataFrame.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![Source DataFrame](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_data_frame.png)

</details>

<details markdown="1">
<summary>focus · 8 examples</summary>


### One category

Only the named category is emphasized.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="Electronics")
```

![One category](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_name.png)

### List of categories

Several categories can be emphasized.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=["Home","Electronics"])
```

![List of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_list.png)

### Tuple of categories

A tuple works like a list.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=("Home","Electronics"))
```

![Tuple of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_tuple.png)

### Set of categories

A set also selects names.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus={"Home","Electronics"})
```

![Set of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_set.png)

### Category color mapping

Map a category to a specific color.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus={"Electronics":"green","Toys":"red"})
```

![Category color mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_dict.png)

### Top score

For dumbbell the score is right minus left; for Pareto it is the displayed total.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="top")
```

![Top score](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_top.png)

### Bottom score

The lowest score is emphasized.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="bottom")
```

![Bottom score](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_bottom.png)

### No emphasis

All categories use the normal color.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=None)
```

![No emphasis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_none.png)

</details>

<details markdown="1">
<summary>unit · 3 examples</summary>


### Display currency

Formatting does not rescale values.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="$")
```

![Display currency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_currency.png)

### Custom unit text

A custom unit is displayed.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="USD")
```

![Custom unit text](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_custom.png)

### No unit

Use plain values.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit=None)
```

![No unit](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_none.png)

</details>

<details markdown="1">
<summary>title · 5 examples</summary>


### Automatic title

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title="auto")
```

![Automatic title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_auto.png)

### Automatic title (True)

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=True)
```

![Automatic title (True)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_true.png)

### Custom title

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title="Comparison of categories")
```

![Custom title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_custom.png)

### No generated title

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=False)
```

![No generated title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_false.png)

### Keep existing title

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=None)
```

![Keep existing title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_none.png)

</details>

<details markdown="1">
<summary>ax · 2 examples</summary>


### Plot in a chosen axis

Run this cell and inspect the actual result.

```python
fig, ax = plt.subplots(figsize=(8, 4))
fl.dumbbell(pair, y="category", left="2025", right="2026", ax=ax)
```

![Plot in a chosen axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_ax_supplied.png)

### Create a new axis

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", ax=None)
```

![Create a new axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_ax_none.png)

</details>

<details markdown="1">
<summary>y · 1 examples</summary>


### Category column

Run this cell and inspect the actual result.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![Category column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_y_category.png)

</details>

<details markdown="1">
<summary>left · 1 examples</summary>


### Left endpoint column

The open dot represents the left column.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![Left endpoint column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_left_first.png)

</details>

<details markdown="1">
<summary>right · 1 examples</summary>


### Right endpoint column

Swapping the columns reverses the signed difference.

```python
fl.dumbbell(pair, y="category", left="2026", right="2025")
```

![Right endpoint column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_right_reverse.png)

</details>

<details markdown="1">
<summary>sort · 2 examples</summary>


### Sort by change: True

True sorts by signed difference, while False keeps source row order.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", sort=True)
```

![Sort by change: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_sort_true.png)

### Sort by change: False

True sorts by signed difference, while False keeps source row order.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", sort=False)
```

![Sort by change: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_sort_false.png)

</details>

<a id="pareto"></a>
## `fl.pareto`

`pareto(data: pandas.core.frame.DataFrame, x: str, y: str | None = None, *, top: int = 10, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>data · 1 examples</summary>


### Source DataFrame

Use named columns from a DataFrame.

```python
fl.pareto(df, x="category", y="revenue")
```

![Source DataFrame](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_data_frame.png)

</details>

<details markdown="1">
<summary>focus · 8 examples</summary>


### One category

Only the named category is emphasized.

```python
fl.pareto(df, x="category", y="revenue", focus="Electronics")
```

![One category](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_name.png)

### List of categories

Several categories can be emphasized.

```python
fl.pareto(df, x="category", y="revenue", focus=["Home","Electronics"])
```

![List of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_list.png)

### Tuple of categories

A tuple works like a list.

```python
fl.pareto(df, x="category", y="revenue", focus=("Home","Electronics"))
```

![Tuple of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_tuple.png)

### Set of categories

A set also selects names.

```python
fl.pareto(df, x="category", y="revenue", focus={"Home","Electronics"})
```

![Set of categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_set.png)

### Category color mapping

Map a category to a specific color.

```python
fl.pareto(df, x="category", y="revenue", focus={"Electronics":"green","Toys":"red"})
```

![Category color mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_dict.png)

### Top score

For dumbbell the score is right minus left; for Pareto it is the displayed total.

```python
fl.pareto(df, x="category", y="revenue", focus="top")
```

![Top score](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_top.png)

### Bottom score

The lowest score is emphasized.

```python
fl.pareto(df, x="category", y="revenue", focus="bottom")
```

![Bottom score](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_bottom.png)

### No emphasis

All categories use the normal color.

```python
fl.pareto(df, x="category", y="revenue", focus=None)
```

![No emphasis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_none.png)

</details>

<details markdown="1">
<summary>unit · 3 examples</summary>


### Display currency

Formatting does not rescale values.

```python
fl.pareto(df, x="category", y="revenue", unit="$")
```

![Display currency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_currency.png)

### Custom unit text

A custom unit is displayed.

```python
fl.pareto(df, x="category", y="revenue", unit="USD")
```

![Custom unit text](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_custom.png)

### No unit

Use plain values.

```python
fl.pareto(df, x="category", y="revenue", unit=None)
```

![No unit](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_none.png)

</details>

<details markdown="1">
<summary>title · 5 examples</summary>


### Automatic title

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", title="auto")
```

![Automatic title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_auto.png)

### Automatic title (True)

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", title=True)
```

![Automatic title (True)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_true.png)

### Custom title

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", title="Comparison of categories")
```

![Custom title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_custom.png)

### No generated title

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", title=False)
```

![No generated title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_false.png)

### Keep existing title

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", title=None)
```

![Keep existing title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_none.png)

</details>

<details markdown="1">
<summary>ax · 2 examples</summary>


### Plot in a chosen axis

Run this cell and inspect the actual result.

```python
fig, ax = plt.subplots(figsize=(8, 4))
fl.pareto(df, x="category", y="revenue", ax=ax)
```

![Plot in a chosen axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_ax_supplied.png)

### Create a new axis

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", ax=None)
```

![Create a new axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_ax_none.png)

</details>

<details markdown="1">
<summary>x · 1 examples</summary>


### Category column

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue")
```

![Category column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_x_category.png)

</details>

<details markdown="1">
<summary>y · 2 examples</summary>


### Metric sum

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue")
```

![Metric sum](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_y_metric.png)

### Count rows

No metric means count, not sum.

```python
fl.pareto(df, x="category", y=None)
```

![Count rows](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_y_count.png)

</details>

<details markdown="1">
<summary>top · 2 examples</summary>


### Top groups and Other

Other aggregates the remaining groups; total share remains 100%.

```python
fl.pareto(df, x="category", y="revenue", top=2)
```

![Top groups and Other](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_top_limited.png)

### Enough groups for all

Run this cell and inspect the actual result.

```python
fl.pareto(df, x="category", y="revenue", top=10)
```

![Enough groups for all](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_top_all.png)

</details>

<a id="flag_outliers"></a>
## `fl.flag_outliers`

`flag_outliers(df, col, group_col=None, id_col=None, whis=1.5, *, min_group_size=4)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>df · 1 examples</summary>


### Source DataFrame

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue")
```

![Source DataFrame](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_df_frame.png)

</details>

<details markdown="1">
<summary>col · 1 examples</summary>


### Change the metric

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "visits")
```

![Change the metric](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_col_other.png)

</details>

<details markdown="1">
<summary>group_col · 4 examples</summary>


### One global fence

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col=None)
```

![One global fence](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_none.png)

### Per-category fences

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category")
```

![Per-category fences](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_str.png)

### Several grouping columns

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df.assign(channel=np.tile(["Online","Store"],60)), "revenue", group_col=["category","channel"])
```

![Several grouping columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_list.png)

### Tuple of grouping columns

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df.assign(channel=np.tile(["Online","Store"],60)), "revenue", group_col=("category","channel"))
```

![Tuple of grouping columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_tuple.png)

</details>

<details markdown="1">
<summary>id_col · 2 examples</summary>


### Use source index

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col=None)
```

![Use source index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_id_col_none.png)

### Actual order IDs

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col="order_id")
```

![Actual order IDs](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_id_col_column.png)

</details>

<details markdown="1">
<summary>whis · 3 examples</summary>


### Stricter IQR fence

A smaller nonnegative multiplier flags more values.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=0.5)
```

![Stricter IQR fence](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_strict.png)

### Common IQR fence

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=1.5)
```

![Common IQR fence](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_standard.png)

### Wider IQR fence

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=3)
```

![Wider IQR fence](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_wide.png)

</details>

<details markdown="1">
<summary>min_group_size · 2 examples</summary>


### Skip small groups

Each category has only 30 rows, so no group qualifies.

```python
fl.flag_outliers(df, "revenue", group_col="category", min_group_size=40)
```

![Skip small groups](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_min_group_size_high.png)

### Default minimum size

Run this cell and inspect the actual result.

```python
fl.flag_outliers(df, "revenue", group_col="category", min_group_size=4)
```

![Default minimum size](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_min_group_size_default.png)

</details>

<a id="profile_data"></a>
## `fl.profile_data`

`profile_data(df)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>df · 2 examples</summary>


### Profile the source

Run this cell and inspect the actual result.

```python
fl.profile_data(df)
```

![Profile the source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_profile_data_df_sample.png)

### Mixed types and missing values

Run this cell and inspect the actual result.

```python
fl.profile_data(pd.DataFrame({"num":[1,None,3],"cat":["a","a",None],"date":pd.to_datetime(["2026-01-01",None,"2026-03-01"])}))
```

![Mixed types and missing values](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_profile_data_df_missing.png)

</details>

<a id="boxplot_report"></a>
## `fl.boxplot_report`

`boxplot_report(data, value, group=None, *, hue=None, id_col=None, whis=1.5, order=None, hue_order=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>data · 1 examples</summary>


### Source observations

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue").summary
```

![Source observations](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_data_frame.png)

</details>

<details markdown="1">
<summary>value · 1 examples</summary>


### Other metric column

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "visits").summary
```

![Other metric column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_value_other.png)

</details>

<details markdown="1">
<summary>group · 2 examples</summary>


### Overall distribution

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group=None).summary
```

![Overall distribution](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_group_none.png)

### Group by category

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category").summary
```

![Group by category](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_group_column.png)

</details>

<details markdown="1">
<summary>hue · 2 examples</summary>


### Nested hue groups

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel").summary
```

![Nested hue groups](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_column.png)

### No secondary groups

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", hue=None).summary
```

![No secondary groups](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_none.png)

</details>

<details markdown="1">
<summary>whis · 3 examples</summary>


### Numeric IQR multiplier

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=2).summary
```

![Numeric IQR multiplier](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_number.png)

### Percentile whiskers

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=(5,95)).summary
```

![Percentile whiskers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_percentiles.png)

### Complete percentile range

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=[0,100]).summary
```

![Complete percentile range](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_list.png)

</details>

<details markdown="1">
<summary>order · 2 examples</summary>


### Group order

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", order=["Electronics","Home"]).summary
```

![Group order](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_order_list.png)

### Native group order

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", order=None).summary
```

![Native group order](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_order_none.png)

</details>

<details markdown="1">
<summary>hue_order · 2 examples</summary>


### Hue order

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel", hue_order=["Store","Online"]).summary
```

![Hue order](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_order_list.png)

### Native hue order

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel", hue_order=None).summary
```

![Native hue order](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_order_none.png)

</details>

<details markdown="1">
<summary>id_col · 2 examples</summary>


### Outlier ID: None

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", id_col=None).outliers
```

![Outlier ID: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_id_col_index.png)

### Outlier ID: "order_id"

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, "revenue", group="category", id_col="order_id").outliers
```

![Outlier ID: "order_id"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_id_col_named.png)

</details>

<a id="get_boxplot_report"></a>
## `fl.get_boxplot_report`

`get_boxplot_report(ax)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>ax · 2 examples</summary>


### Read attached box statistics

Run this cell and inspect the actual result.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
fl.get_boxplot_report(ax).summary
```

![Read attached box statistics](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_boxplot_report_ax_verified.png)

### Unverified source status

Run this cell and inspect the actual result.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
print(fl.get_boxplot_report(ax).status)
```

![Unverified source status](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_boxplot_report_ax_unbound.png)

</details>

<a id="boxplotreport"></a>
## `fl.BoxplotReport`

`BoxplotReport(summary: pandas.core.frame.DataFrame, outliers: pandas.core.frame.DataFrame, metric: str | None, id_source: str, status: str, group: str | None = None, hue: str | None = None) -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>result · 2 examples</summary>


### Summary table

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, 'revenue', 'category').summary
```

![Summary table](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_result_summary.png)

### Outlier table

Run this cell and inspect the actual result.

```python
fl.boxplot_report(ab, 'revenue', 'category', id_col='order_id').outliers
```

![Outlier table](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_result_outliers.png)

</details>

<details markdown="1">
<summary>metric · 1 examples</summary>


### Report field: metric

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.metric)
```

![Report field: metric](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_metric_field.png)

</details>

<details markdown="1">
<summary>id_source · 1 examples</summary>


### Report field: id_source

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.id_source)
```

![Report field: id_source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_id_source_field.png)

</details>

<details markdown="1">
<summary>status · 1 examples</summary>


### Report field: status

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.status)
```

![Report field: status](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_status_field.png)

</details>

<details markdown="1">
<summary>group · 1 examples</summary>


### Report field: group

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.group)
```

![Report field: group](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_group_field.png)

</details>

<details markdown="1">
<summary>hue · 1 examples</summary>


### Report field: hue

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.hue)
```

![Report field: hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_hue_field.png)

</details>

<details markdown="1">
<summary>summary · 1 examples</summary>


### Report field: summary

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
report.summary
```

![Report field: summary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_summary_actual.png)

</details>

<details markdown="1">
<summary>outliers · 1 examples</summary>


### Report field: outliers

Run this cell and inspect the actual result.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
report.outliers
```

![Report field: outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_outliers_actual.png)

</details>

<a id="important_points"></a>
## `fl.important_points`

`important_points(x: Sequence, y: Sequence, *, kind='line', max_points=6)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>kind · 5 examples</summary>


### Kind: line

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="line")])
```

![Kind: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_line.png)

### Kind: scatter

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="scatter")])
```

![Kind: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_scatter.png)

### Kind: bar

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="bar")])
```

![Kind: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_bar.png)

### Kind: density

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="density")])
```

![Kind: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_density.png)

### Kind: hist

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="hist")])
```

![Kind: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_hist.png)

</details>

<details markdown="1">
<summary>x · 4 examples</summary>


### X: list

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [2,8,1,7,3])])
```

![X: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_list.png)

### X: array

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points(np.array([1,2,3,4,5]), [2,8,1,7,3])])
```

![X: array](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_array.png)

### X: series

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points(pd.Series([1,2,3,4,5]), [2,8,1,7,3])])
```

![X: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_series.png)

### X: tuple

Run this cell and inspect the actual result.

```python
pd.DataFrame([vars(p) for p in fl.important_points((1,2,3,4,5), [2,8,1,7,3])])
```

![X: tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_tuple.png)

</details>

<details markdown="1">
<summary>y · 1 examples</summary>


### Y with a missing value

Missing values break line adjacency.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,np.nan,2,5,3])])
```

![Y with a missing value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_y_missing.png)

</details>

<details markdown="1">
<summary>max_points · 3 examples</summary>


### Point budget: 0

Run this cell and inspect the actual result.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=0))
```

![Point budget: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_0.png)

### Point budget: 2

Run this cell and inspect the actual result.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=2))
```

![Point budget: 2](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_2.png)

### Point budget: 6

Run this cell and inspect the actual result.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=6))
```

![Point budget: 6](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_6.png)

</details>

<a id="point"></a>
## `fl.Point`

`Point(index: int, x: Any, y: Any, reason: str, priority: int) -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fields · 1 examples</summary>


### Point record fields

Point is a result record; creating one does not draw a chart.

```python
print(vars(fl.Point(index=0, x="A", y=12, reason="Max", priority=0)))
```

![Point record fields](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_fields_record.png)

</details>

<details markdown="1">
<summary>index · 1 examples</summary>


### Point field: index

Run this cell and inspect the actual result.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.index)
```

![Point field: index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_index_actual.png)

</details>

<details markdown="1">
<summary>x · 1 examples</summary>


### Point field: x

Run this cell and inspect the actual result.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.x)
```

![Point field: x](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_x_actual.png)

</details>

<details markdown="1">
<summary>y · 1 examples</summary>


### Point field: y

Run this cell and inspect the actual result.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.y)
```

![Point field: y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_y_actual.png)

</details>

<details markdown="1">
<summary>reason · 1 examples</summary>


### Point field: reason

Run this cell and inspect the actual result.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.reason)
```

![Point field: reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_reason_actual.png)

</details>

<details markdown="1">
<summary>priority · 1 examples</summary>


### Point field: priority

Run this cell and inspect the actual result.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.priority)
```

![Point field: priority](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_priority_actual.png)

</details>

<a id="mark"></a>
## `fl.Mark`

`Mark(x: Any, y: Any, label: str, reason: str, priority: int = 0, offset_source: Any = None, display_label: str | None = None, series: str | None = None, color: Any = None, side: str | None = None) -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fields · 1 examples</summary>


### Mark record fields

Mark describes a candidate. It is not a request to render it; offset_source is a collection/index pair used for dynamic points.

```python
print(vars(fl.Mark(x=1, y=12, label="12", reason="Max", priority=0, display_label="12", series="North", color="red", side="up")))
```

![Mark record fields](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_fields_record.png)

</details>

<details markdown="1">
<summary>x · 1 examples</summary>


### Mark field: x

The record alone does not draw an annotation.

```python
print(fl.Mark(x=2, y=12, label="12", reason="Value").x)
```

![Mark field: x](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_x_record.png)

</details>

<details markdown="1">
<summary>y · 1 examples</summary>


### Mark field: y

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=9, label="12", reason="Value").y)
```

![Mark field: y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_y_record.png)

</details>

<details markdown="1">
<summary>label · 1 examples</summary>


### Mark field: label

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="Peak: 9", reason="Value").label)
```

![Mark field: label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_label_record.png)

</details>

<details markdown="1">
<summary>reason · 1 examples</summary>


### Mark field: reason

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Max").reason)
```

![Mark field: reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_reason_record.png)

</details>

<details markdown="1">
<summary>priority · 1 examples</summary>


### Mark field: priority

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", priority=1).priority)
```

![Mark field: priority](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_priority_record.png)

</details>

<details markdown="1">
<summary>display_label · 1 examples</summary>


### Mark field: display_label

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", display_label="9").display_label)
```

![Mark field: display_label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_display_label_record.png)

</details>

<details markdown="1">
<summary>series · 1 examples</summary>


### Mark field: series

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", series="North").series)
```

![Mark field: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_series_record.png)

</details>

<details markdown="1">
<summary>color · 1 examples</summary>


### Mark field: color

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", color="teal").color)
```

![Mark field: color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_color_record.png)

</details>

<details markdown="1">
<summary>side · 6 examples</summary>


### Mark field: side

The record alone does not draw an annotation.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", side="up").side)
```

![Mark field: side](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_record.png)

### Preferred side: up

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value",side="up").side)
```

![Preferred side: up](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_up.png)

### Preferred side: down

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value",side="down").side)
```

![Preferred side: down](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_down.png)

### Preferred side: left

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value",side="left").side)
```

![Preferred side: left](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_left.png)

### Preferred side: right

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value",side="right").side)
```

![Preferred side: right](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_right.png)

### No preferred side

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value",side=None).side)
```

![No preferred side](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_none.png)

</details>

<details markdown="1">
<summary>offset_source · 2 examples</summary>


### No dynamic source

Run this cell and inspect the actual result.

```python
print(fl.Mark(1,12,"12","Value").offset_source)
```

![No dynamic source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_offset_source_none.png)

### Dynamic point index

Offset source is a real (collection, index) pair, not a row ID.

```python
fig, ax=plt.subplots()
collection=ax.scatter([1,2],[4,5])
mark=fl.Mark(1,4,"4","Value",offset_source=(collection,0))
print(mark.offset_source[1])
```

![Dynamic point index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_offset_source_pair.png)

</details>

<a id="format_number"></a>
## `fl.format_number`

`format_number(value, fmt=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>value · 8 examples</summary>


### Integer

Run this cell and inspect the actual result.

```python
print(fl.format_number(65432))
```

![Integer](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_integer.png)

### Decimal

Run this cell and inspect the actual result.

```python
print(fl.format_number(12.34567))
```

![Decimal](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_decimal.png)

### Tiny nonzero

Run this cell and inspect the actual result.

```python
print(fl.format_number(0.0000023))
```

![Tiny nonzero](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_tiny.png)

### Large value

Run this cell and inspect the actual result.

```python
print(fl.format_number(1e13))
```

![Large value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_big.png)

### Missing value

Run this cell and inspect the actual result.

```python
print(fl.format_number(np.nan))
```

![Missing value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_none.png)

### Infinity

Run this cell and inspect the actual result.

```python
print(fl.format_number(np.inf))
```

![Infinity](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_inf.png)

### Negative number

Run this cell and inspect the actual result.

```python
print(fl.format_number(-1200.5))
```

![Negative number](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_negative.png)

### Zero

Run this cell and inspect the actual result.

```python
print(fl.format_number(0))
```

![Zero](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_zero.png)

</details>

<details markdown="1">
<summary>fmt · 5 examples</summary>


### Format: None

Run this cell and inspect the actual result.

```python
print(fl.format_number(1234.567, None))
```

![Format: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_none.png)

### Format: ".2f"

Run this cell and inspect the actual result.

```python
print(fl.format_number(1234.567, ".2f"))
```

![Format: ".2f"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_decimals.png)

### Format: ",.0f"

Run this cell and inspect the actual result.

```python
print(fl.format_number(1234.567, ",.0f"))
```

![Format: ",.0f"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_commas.png)

### Format: ".2e"

Run this cell and inspect the actual result.

```python
print(fl.format_number(1234.567, ".2e"))
```

![Format: ".2e"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_scientific.png)

### Format: ".1%"

Run this cell and inspect the actual result.

```python
print(fl.format_number(1234.567, ".1%"))
```

![Format: ".1%"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_percent.png)

</details>

<a id="human_fmt"></a>
## `fl.human_fmt`

`human_fmt(value, pos=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>value · 7 examples</summary>


### Compact value: zero

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(0))
```

![Compact value: zero](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_zero.png)

### Compact value: small

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(123))
```

![Compact value: small](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_small.png)

### Compact value: k

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(12000))
```

![Compact value: k](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_k.png)

### Compact value: m

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(12000000))
```

![Compact value: m](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_m.png)

### Compact value: b

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(12000000000))
```

![Compact value: b](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_b.png)

### Compact value: t

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(12000000000000))
```

![Compact value: t](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_t.png)

### Compact value: negative

Run this cell and inspect the actual result.

```python
print(fl.human_fmt(-1250000))
```

![Compact value: negative](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_negative.png)

</details>

<details markdown="1">
<summary>pos · 1 examples</summary>


### Tick formatter position

pos is accepted for Matplotlib formatters; does not affect the formatted value.

```python
print(fl.human_fmt(12000, pos=3))
```

![Tick formatter position](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_pos_tick.png)

</details>

<a id="palette"></a>
## `fl.PALETTE`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>value · 1 examples</summary>


### Bundled default palette

Run this cell and inspect the actual result.

```python
print(fl.PALETTE)
```

![Bundled default palette](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_palette_value_colors.png)

</details>

<a id="label_bars"></a>
## `fl.label_bars`

`label_bars(ax, fmt=None, pct=False, hide_zero=True, label_type='edge', fontsize=9, padding=3, expand=0.14, *, max_labels=14, highlight=True)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fmt · 2 examples</summary>


### Default number formatting

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fmt=None)
```

![Default number formatting](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fmt_default.png)

### Python format specifier

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fmt=",.1f")
```

![Python format specifier](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fmt_custom.png)

</details>

<details markdown="1">
<summary>fontsize · 1 examples</summary>


### Larger labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fontsize=13)
```

![Larger labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fontsize_large.png)

</details>

<details markdown="1">
<summary>max_labels · 2 examples</summary>


### Limit labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, max_labels=2)
```

![Limit labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_max_labels_limited.png)

### No labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, max_labels=0)
```

![No labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_max_labels_zero.png)

</details>

<details markdown="1">
<summary>highlight · 2 examples</summary>


### Highlight extrema

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, highlight=True)
```

![Highlight extrema](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_highlight_true.png)

### Uniform values

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, highlight=False)
```

![Uniform values](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_highlight_false.png)

</details>

<details markdown="1">
<summary>label_type · 2 examples</summary>


### Edge labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="edge")
```

![Edge labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_label_type_edge.png)

### Center labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="center")
```

![Center labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_label_type_center.png)

</details>

<details markdown="1">
<summary>expand · 1 examples</summary>


### Compatibility expand parameter

In 0.4.2 this accepted argument has no effect; the placement engine manages space.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, expand=.3)
```

![Compatibility expand parameter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_expand_compat.png)

</details>

<details markdown="1">
<summary>pct · 2 examples</summary>


### Percent text: True

Values are already in 0–100 units; this option adds a percent sign, it does not calculate shares.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[20,30,50])
fl.label_bars(ax, pct=True)
```

![Percent text: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_pct_true.png)

### Percent text: False

Values are already in 0–100 units; this option adds a percent sign, it does not calculate shares.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[20,30,50])
fl.label_bars(ax, pct=False)
```

![Percent text: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_pct_false.png)

</details>

<details markdown="1">
<summary>hide_zero · 2 examples</summary>


### Hide zero: True

Run this cell and inspect the actual result.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[12,0,20])
fl.label_bars(ax, hide_zero=True)
```

![Hide zero: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_hide_zero_true.png)

### Hide zero: False

Run this cell and inspect the actual result.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[12,0,20])
fl.label_bars(ax, hide_zero=False)
```

![Hide zero: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_hide_zero_false.png)

</details>

<details markdown="1">
<summary>padding · 1 examples</summary>


### Center-label padding

Padding is passed to the native center placement; in edge mode it is not used in 0.4.2.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="center", padding=12)
```

![Center-label padding](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_padding_center.png)

</details>

<details markdown="1">
<summary>ax · 1 examples</summary>


### Horizontal bars

Run this cell and inspect the actual result.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.label_bars(ax)
```

![Horizontal bars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_ax_horizontal.png)

</details>

<a id="style_ax"></a>
## `fl.style_ax`

`style_ax(ax, title=None, subtitle=None, xlabel=None, ylabel=None, source=None, compact_y=False, compact_x=False, rotate_x=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>title · 1 examples</summary>


### Title

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, title="Revenue by category")
```

![Title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_title_text.png)

</details>

<details markdown="1">
<summary>subtitle · 1 examples</summary>


### Subtitle

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, subtitle="Mean revenue per order")
```

![Subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_subtitle_text.png)

</details>

<details markdown="1">
<summary>xlabel · 1 examples</summary>


### X-axis label

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, xlabel="Product category")
```

![X-axis label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_xlabel_text.png)

</details>

<details markdown="1">
<summary>ylabel · 1 examples</summary>


### Y-axis label

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, ylabel="Mean revenue")
```

![Y-axis label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_ylabel_text.png)

</details>

<details markdown="1">
<summary>source · 1 examples</summary>


### Source footnote

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, source="ERP 2026")
```

![Source footnote](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_source_text.png)

</details>

<details markdown="1">
<summary>rotate_x · 2 examples</summary>


### Rotate tick labels

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, rotate_x=35)
```

![Rotate tick labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_rotate_x_degrees.png)

### Keep native rotation

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, rotate_x=None)
```

![Keep native rotation](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_rotate_x_none.png)

</details>

<details markdown="1">
<summary>compact_y · 2 examples</summary>


### Compact Y values

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=True)
```

![Compact Y values](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_y_true.png)

### Keep Y formatting

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=False)
```

![Keep Y formatting](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_y_false.png)

</details>

<details markdown="1">
<summary>compact_x · 2 examples</summary>


### Compact X: True

Run this cell and inspect the actual result.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.style_ax(ax, compact_x=True)
```

![Compact X: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_x_true.png)

### Compact X: False

Run this cell and inspect the actual result.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.style_ax(ax, compact_x=False)
```

![Compact X: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_x_false.png)

</details>

<details markdown="1">
<summary>ax · 1 examples</summary>


### Style a native axis

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax)
```

![Style a native axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_ax_axis.png)

</details>

<a id="add_refline"></a>
## `fl.add_refline`

`add_refline(ax, value, axis='y', label=None, color=None, ls='--', lw=1.3, *, show_value=True)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>label · 2 examples</summary>


### Default numeric label

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label=None)
```

![Default numeric label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_label_none.png)

### Named target

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target")
```

![Named target](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_label_text.png)

</details>

<details markdown="1">
<summary>color · 4 examples</summary>


### Theme accent

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color=None)
```

![Theme accent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_default.png)

### Named color

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color="green")
```

![Named color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_name.png)

### HEX color

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color="#8c52a2")
```

![HEX color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_hex.png)

### RGB tuple

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color=(.2,.3,.7))
```

![RGB tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_rgb.png)

</details>

<details markdown="1">
<summary>ls · 5 examples</summary>


### Solid line

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="-")
```

![Solid line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_solid.png)

### Dashed line

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="--")
```

![Dashed line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dash.png)

### Dotted line

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls=":")
```

![Dotted line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dot.png)

### Dash-dot line

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="-.")
```

![Dash-dot line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dashdot.png)

### Custom dash pattern

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls=(0,(5,2,1,2)))
```

![Custom dash pattern](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_tuple.png)

</details>

<details markdown="1">
<summary>lw · 1 examples</summary>


### Thicker reference line

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, lw=3)
```

![Thicker reference line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_lw_wide.png)

</details>

<details markdown="1">
<summary>show_value · 2 examples</summary>


### Label and value

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target", show_value=True)
```

![Label and value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_show_value_true.png)

### Label without value

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target", show_value=False)
```

![Label without value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_show_value_false.png)

</details>

<details markdown="1">
<summary>ax · 1 examples</summary>


### Add a target to an axis

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000)
```

![Add a target to an axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ax_axis.png)

</details>

<details markdown="1">
<summary>value · 2 examples</summary>


### Fixed numeric target

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000)
```

![Fixed numeric target](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_value_number.png)

### Date target

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.add_refline(ax, pd.Timestamp("2026-06-01"), axis="x", label="Launch")
```

![Date target](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_value_date.png)

</details>

<details markdown="1">
<summary>axis · 2 examples</summary>


### Horizontal reference

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, axis="y")
```

![Horizontal reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_axis_y.png)

### Vertical reference

Run this cell and inspect the actual result.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.add_refline(ax, 65000, axis="x")
```

![Vertical reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_axis_x.png)

</details>

<a id="annotate"></a>
## `fl.annotate`

`annotate(ax, kind='line', *, max_labels=12, fmt=None, stat=None, horizontal=False, hist_multiple=None, highlight_mode='auto')`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>kind · 11 examples</summary>


### Chart kind: bar

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar")
```

![Chart kind: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_bar.png)

### Chart kind: count

Run this cell and inspect the actual result.

```python
ax = sns.countplot(data=df, x="category")
fl.annotate(ax, kind="count")
```

![Chart kind: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_count.png)

### Chart kind: hist

Run this cell and inspect the actual result.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.annotate(ax, kind="hist")
```

![Chart kind: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_hist.png)

### Chart kind: line

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, kind="line")
```

![Chart kind: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_line.png)

### Chart kind: density

Run this cell and inspect the actual result.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.annotate(ax, kind="density")
```

![Chart kind: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_density.png)

### Chart kind: point

Run this cell and inspect the actual result.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="point")
```

![Chart kind: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_point.png)

### Chart kind: scatter

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter")
```

![Chart kind: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_scatter.png)

### Chart kind: categorical

Run this cell and inspect the actual result.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
fl.annotate(ax, kind="categorical")
```

![Chart kind: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_categorical.png)

### Chart kind: box

Run this cell and inspect the actual result.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fl.annotate(ax, kind="box")
```

![Chart kind: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_box.png)

### Chart kind: heatmap

Run this cell and inspect the actual result.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
fl.annotate(ax, kind="heatmap")
```

![Chart kind: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_heatmap.png)

### Chart kind: ecdf

Run this cell and inspect the actual result.

```python
ax = sns.ecdfplot(data=df, x="revenue")
fl.annotate(ax, kind="ecdf")
```

![Chart kind: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_ecdf.png)

</details>

<details markdown="1">
<summary>ax · 1 examples</summary>


### Annotate native line

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
```

![Annotate native line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_ax_native.png)

</details>

<details markdown="1">
<summary>max_labels · 3 examples</summary>


### Label budget: 0

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=0)
```

![Label budget: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_0.png)

### Label budget: 3

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=3)
```

![Label budget: 3](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_3.png)

### Label budget: 12

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=12)
```

![Label budget: 12](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_12.png)

</details>

<details markdown="1">
<summary>highlight_mode · 3 examples</summary>


### Annotation mode: auto

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="auto")
```

![Annotation mode: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_auto.png)

### Annotation mode: focus

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="focus")
```

![Annotation mode: focus](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_focus.png)

### Annotation mode: detail

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="detail")
```

![Annotation mode: detail](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_detail.png)

</details>

<details markdown="1">
<summary>fmt · 2 examples</summary>


### Numeric label format

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar", fmt=",.1f")
```

![Numeric label format](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_fmt_custom.png)

### Automatic label format

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar", fmt=None)
```

![Automatic label format](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_fmt_none.png)

</details>

<details markdown="1">
<summary>stat · 9 examples</summary>


### Histogram stat: count

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="count")
fl.annotate(ax, kind="hist", stat="count")
```

![Histogram stat: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_count.png)

### Histogram stat: frequency

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="frequency")
fl.annotate(ax, kind="hist", stat="frequency")
```

![Histogram stat: frequency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_frequency.png)

### Histogram stat: density

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="density")
fl.annotate(ax, kind="hist", stat="density")
```

![Histogram stat: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_density.png)

### Histogram stat: probability

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="probability")
fl.annotate(ax, kind="hist", stat="probability")
```

![Histogram stat: probability](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_probability.png)

### Histogram stat: proportion

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="proportion")
fl.annotate(ax, kind="hist", stat="proportion")
```

![Histogram stat: proportion](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_proportion.png)

### Histogram stat: percent

Match the native histogram's statistic; annotate does not change bin heights.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="percent")
fl.annotate(ax, kind="hist", stat="percent")
```

![Histogram stat: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_percent.png)

### ECDF stat: proportion

Run this cell and inspect the actual result.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="proportion")
fl.annotate(ax, kind="ecdf", stat="proportion")
```

![ECDF stat: proportion](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_proportion.png)

### ECDF stat: percent

Run this cell and inspect the actual result.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="percent")
fl.annotate(ax, kind="ecdf", stat="percent")
```

![ECDF stat: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_percent.png)

### ECDF stat: count

Run this cell and inspect the actual result.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="count")
fl.annotate(ax, kind="ecdf", stat="count")
```

![ECDF stat: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_count.png)

</details>

<details markdown="1">
<summary>hist_multiple · 5 examples</summary>


### Histogram multiple: layer

The native histogram defines the geometry; the helper recognizes stacked bins specially.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="layer")
fl.annotate(ax, kind="hist", hist_multiple="layer")
```

![Histogram multiple: layer](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_layer.png)

### Histogram multiple: dodge

The native histogram defines the geometry; the helper recognizes stacked bins specially.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="dodge")
fl.annotate(ax, kind="hist", hist_multiple="dodge")
```

![Histogram multiple: dodge](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_dodge.png)

### Histogram multiple: stack

The native histogram defines the geometry; the helper recognizes stacked bins specially.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="stack")
fl.annotate(ax, kind="hist", hist_multiple="stack")
```

![Histogram multiple: stack](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_stack.png)

### Histogram multiple: fill

The native histogram defines the geometry; the helper recognizes stacked bins specially.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="fill")
fl.annotate(ax, kind="hist", hist_multiple="fill")
```

![Histogram multiple: fill](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_fill.png)

### Single histogram

Run this cell and inspect the actual result.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.annotate(ax, kind="hist", hist_multiple=None)
```

![Single histogram](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_none.png)

</details>

<details markdown="1">
<summary>horizontal · 2 examples</summary>


### Horizontal density

Run this cell and inspect the actual result.

```python
ax=sns.kdeplot(data=df,y="revenue")
fl.annotate(ax, kind="density", horizontal=True)
```

![Horizontal density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_horizontal_true.png)

### Vertical density

Run this cell and inspect the actual result.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.annotate(ax, kind="density", horizontal=False)
```

![Vertical density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_horizontal_false.png)

</details>

<a id="get_marks"></a>
## `fl.get_marks`

`get_marks(ax)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>ax · 2 examples</summary>


### Inspect rendered labels

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
ax.figure.canvas.draw()
fl.get_marks(ax)
```

![Inspect rendered labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_marks_ax_drawn.png)

### Before the first draw

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
fl.get_marks(ax)
```

![Before the first draw](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_marks_ax_undrawn.png)

</details>

<a id="get_chart_report"></a>
## `fl.get_chart_report`

`get_chart_report(ax)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>ax · 2 examples</summary>


### Inspect rendered labels

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
ax.figure.canvas.draw()
fl.get_chart_report(ax)
```

![Inspect rendered labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_chart_report_ax_drawn.png)

### Before the first draw

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
fl.get_chart_report(ax)
```

![Before the first draw](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_chart_report_ax_undrawn.png)

</details>

<a id="insights"></a>
## `fl.insights`

`insights(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure) -> farinam_lab.insight_report.InsightReport`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>ax_or_fig · 2 examples</summary>


### Axis insights

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_markdown())
```

![Axis insights](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insights_ax_or_fig_axis.png)

### Figure insights

Run this cell and inspect the actual result.

```python
fig, axes=plt.subplots(1,2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=axes[0]).fl.setup()
sns.histplot(data=df,x="revenue",ax=axes[1]).fl.setup()
print(fl.insights(fig).to_markdown())
```

![Figure insights](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insights_ax_or_fig_figure.png)

</details>

<a id="insightreport"></a>
## `fl.InsightReport`

`InsightReport(panels: list[dict[str, typing.Any]]) -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>panels · 2 examples</summary>


### Structured dictionary

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_dict()['panels'][0]['rendered'])
```

![Structured dictionary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insightreport_panels_dict.png)

### Markdown report

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_markdown())
```

![Markdown report](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insightreport_panels_markdown.png)

</details>

<a id="configure_layout"></a>
## `fl.configure_layout`

`configure_layout(**changes)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>min_width · 1 examples</summary>


### Set min_width

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(min_width=6.5), 'min_width'))
```

![Set min_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_min_width_configured.png)

</details>

<details markdown="1">
<summary>max_width · 1 examples</summary>


### Set max_width

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(max_width=9), 'max_width'))
```

![Set max_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_width_configured.png)

</details>

<details markdown="1">
<summary>min_height · 1 examples</summary>


### Set min_height

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(min_height=4.8), 'min_height'))
```

![Set min_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_min_height_configured.png)

</details>

<details markdown="1">
<summary>max_height · 1 examples</summary>


### Set max_height

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(max_height=8), 'max_height'))
```

![Set max_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_height_configured.png)

</details>

<details markdown="1">
<summary>base_height · 1 examples</summary>


### Set base_height

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(base_height=5.2), 'base_height'))
```

![Set base_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_base_height_configured.png)

</details>

<details markdown="1">
<summary>category_space · 1 examples</summary>


### Set category_space

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(category_space=0.8), 'category_space'))
```

![Set category_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_category_space_configured.png)

</details>

<details markdown="1">
<summary>label_space · 1 examples</summary>


### Set label_space

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(label_space=0.11), 'label_space'))
```

![Set label_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_label_space_configured.png)

</details>

<details markdown="1">
<summary>tick_char_inches · 1 examples</summary>


### Set tick_char_inches

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(tick_char_inches=0.11), 'tick_char_inches'))
```

![Set tick_char_inches](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_tick_char_inches_configured.png)

</details>

<details markdown="1">
<summary>dense_tick_angle · 1 examples</summary>


### Set dense_tick_angle

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(dense_tick_angle=30), 'dense_tick_angle'))
```

![Set dense_tick_angle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_dense_tick_angle_configured.png)

</details>

<details markdown="1">
<summary>legend_space · 1 examples</summary>


### Set legend_space

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(legend_space=0.4), 'legend_space'))
```

![Set legend_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_legend_space_configured.png)

</details>

<details markdown="1">
<summary>facet_gap · 1 examples</summary>


### Set facet_gap

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(facet_gap=0.6), 'facet_gap'))
```

![Set facet_gap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_facet_gap_configured.png)

</details>

<details markdown="1">
<summary>plotly_pixels_per_inch · 1 examples</summary>


### Set plotly_pixels_per_inch

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(plotly_pixels_per_inch=110), 'plotly_pixels_per_inch'))
```

![Set plotly_pixels_per_inch](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_plotly_pixels_per_inch_configured.png)

</details>

<details markdown="1">
<summary>box_width · 1 examples</summary>


### Set box_width

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(box_width=0.35), 'box_width'))
```

![Set box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_box_width_configured.png)

</details>

<details markdown="1">
<summary>grouped_box_width · 1 examples</summary>


### Set grouped_box_width

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(grouped_box_width=0.5), 'grouped_box_width'))
```

![Set grouped_box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_grouped_box_width_configured.png)

</details>

<details markdown="1">
<summary>max_inline_vector_points · 1 examples</summary>


### Set max_inline_vector_points

The printed value is the active reusable policy. Only relevant chart/layout paths consume it.

```python
print(getattr(fl.configure_layout(max_inline_vector_points=3000), 'max_inline_vector_points'))
```

![Set max_inline_vector_points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_inline_vector_points_configured.png)

</details>

<details markdown="1">
<summary>changes · 1 examples</summary>


### Keyword mapping

Run this cell and inspect the actual result.

```python
print(fl.configure_layout(**{"base_height":5.4}).base_height)
```

![Keyword mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_changes_mapping.png)

</details>

<a id="layoutpolicy"></a>
## `fl.LayoutPolicy`

`LayoutPolicy(min_width: float = 5.2, max_width: float = 12.5, min_height: float = 3.8, max_height: float = 10.0, base_height: float = 4.65, category_space: float = 0.52, label_space: float = 0.065, tick_char_inches: float = 0.075, dense_tick_angle: float = 45.0, legend_space: float = 0.2, facet_gap: float = 0.35, plotly_pixels_per_inch: float = 92.0, box_width: float = 0.56, grouped_box_width: float = 0.72, max_inline_vector_points: float = 8000) -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>min_width · 1 examples</summary>


### Construct: min_width

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(min_width=6.5).min_width)
```

![Construct: min_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_min_width_construct.png)

</details>

<details markdown="1">
<summary>max_width · 1 examples</summary>


### Construct: max_width

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(max_width=9).max_width)
```

![Construct: max_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_width_construct.png)

</details>

<details markdown="1">
<summary>min_height · 1 examples</summary>


### Construct: min_height

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(min_height=4.8).min_height)
```

![Construct: min_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_min_height_construct.png)

</details>

<details markdown="1">
<summary>max_height · 1 examples</summary>


### Construct: max_height

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(max_height=8).max_height)
```

![Construct: max_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_height_construct.png)

</details>

<details markdown="1">
<summary>base_height · 1 examples</summary>


### Construct: base_height

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(base_height=5.2).base_height)
```

![Construct: base_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_base_height_construct.png)

</details>

<details markdown="1">
<summary>category_space · 1 examples</summary>


### Construct: category_space

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(category_space=0.8).category_space)
```

![Construct: category_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_category_space_construct.png)

</details>

<details markdown="1">
<summary>label_space · 1 examples</summary>


### Construct: label_space

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(label_space=0.11).label_space)
```

![Construct: label_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_label_space_construct.png)

</details>

<details markdown="1">
<summary>tick_char_inches · 1 examples</summary>


### Construct: tick_char_inches

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(tick_char_inches=0.11).tick_char_inches)
```

![Construct: tick_char_inches](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_tick_char_inches_construct.png)

</details>

<details markdown="1">
<summary>dense_tick_angle · 1 examples</summary>


### Construct: dense_tick_angle

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(dense_tick_angle=30).dense_tick_angle)
```

![Construct: dense_tick_angle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_dense_tick_angle_construct.png)

</details>

<details markdown="1">
<summary>legend_space · 1 examples</summary>


### Construct: legend_space

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(legend_space=0.4).legend_space)
```

![Construct: legend_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_legend_space_construct.png)

</details>

<details markdown="1">
<summary>facet_gap · 1 examples</summary>


### Construct: facet_gap

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(facet_gap=0.6).facet_gap)
```

![Construct: facet_gap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_facet_gap_construct.png)

</details>

<details markdown="1">
<summary>plotly_pixels_per_inch · 1 examples</summary>


### Construct: plotly_pixels_per_inch

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(plotly_pixels_per_inch=110).plotly_pixels_per_inch)
```

![Construct: plotly_pixels_per_inch](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_plotly_pixels_per_inch_construct.png)

</details>

<details markdown="1">
<summary>box_width · 1 examples</summary>


### Construct: box_width

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(box_width=0.35).box_width)
```

![Construct: box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_box_width_construct.png)

</details>

<details markdown="1">
<summary>grouped_box_width · 1 examples</summary>


### Construct: grouped_box_width

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(grouped_box_width=0.5).grouped_box_width)
```

![Construct: grouped_box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_grouped_box_width_construct.png)

</details>

<details markdown="1">
<summary>max_inline_vector_points · 1 examples</summary>


### Construct: max_inline_vector_points

Constructing an immutable policy value does not activate it; use configure_layout to apply.

```python
print(fl.LayoutPolicy(max_inline_vector_points=3000).max_inline_vector_points)
```

![Construct: max_inline_vector_points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_inline_vector_points_construct.png)

</details>

<a id="get_layout_policy"></a>
## `fl.get_layout_policy`

`get_layout_policy()`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>state · 1 examples</summary>


### Read active layout policy

Run this cell and inspect the actual result.

```python
print(fl.get_layout_policy())
```

![Read active layout policy](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_layout_policy_state_current.png)

</details>

<a id="reset_layout_policy"></a>
## `fl.reset_layout_policy`

`reset_layout_policy()`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>state · 1 examples</summary>


### Restore default dimensions

Run this cell and inspect the actual result.

```python
fl.configure_layout(base_height=6)
print(fl.reset_layout_policy().base_height)
```

![Restore default dimensions](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_layout_policy_state_reset.png)

</details>

<a id="content_size"></a>
## `fl.content_size`

`content_size(kind='line', *, x_categories=0, y_categories=0, x_label_chars=0, y_label_chars=0, series=1, rows=1, cols=1)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>kind · 24 examples</summary>


### Suggested size: line

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="line"))
```

![Suggested size: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_line.png)

### Suggested size: point

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="point"))
```

![Suggested size: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_point.png)

### Suggested size: bar

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="bar"))
```

![Suggested size: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_bar.png)

### Suggested size: count

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="count"))
```

![Suggested size: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_count.png)

### Suggested size: box

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="box"))
```

![Suggested size: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_box.png)

### Suggested size: scatter

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="scatter"))
```

![Suggested size: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter.png)

### Suggested size: categorical

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="categorical"))
```

![Suggested size: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_categorical.png)

### Suggested size: hist

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="hist"))
```

![Suggested size: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_hist.png)

### Suggested size: density

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="density"))
```

![Suggested size: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_density.png)

### Suggested size: ecdf

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="ecdf"))
```

![Suggested size: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_ecdf.png)

### Suggested size: heatmap

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="heatmap"))
```

![Suggested size: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_heatmap.png)

### Suggested size: pie

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="pie"))
```

![Suggested size: pie](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_pie.png)

### Suggested size: violin

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="violin"))
```

![Suggested size: violin](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_violin.png)

### Suggested size: funnel

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="funnel"))
```

![Suggested size: funnel](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_funnel.png)

### Suggested size: area

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="area"))
```

![Suggested size: area](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_area.png)

### Suggested size: scatter_3d

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="scatter_3d"))
```

![Suggested size: scatter_3d](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter_3d.png)

### Suggested size: scatter_matrix

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="scatter_matrix"))
```

![Suggested size: scatter_matrix](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter_matrix.png)

### Suggested size: joint

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="joint"))
```

![Suggested size: joint](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_joint.png)

### Suggested size: rug

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="rug"))
```

![Suggested size: rug](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_rug.png)

### Suggested size: boxen

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="boxen"))
```

![Suggested size: boxen](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_boxen.png)

### Suggested size: image

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="image"))
```

![Suggested size: image](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_image.png)

### Suggested size: stack

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="stack"))
```

![Suggested size: stack](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_stack.png)

### Suggested size: hexbin

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="hexbin"))
```

![Suggested size: hexbin](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_hexbin.png)

### Suggested size: unknown

The pair is (width, height) in inches. Unknown kinds use a generic fallback.

```python
print(fl.content_size(kind="unknown"))
```

![Suggested size: unknown](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_unknown.png)

</details>

<details markdown="1">
<summary>x_categories · 1 examples</summary>


### Sizing input: x_categories

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", x_categories=18))
```

![Sizing input: x_categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_x_categories_changed.png)

</details>

<details markdown="1">
<summary>y_categories · 1 examples</summary>


### Sizing input: y_categories

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", y_categories=15))
```

![Sizing input: y_categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_y_categories_changed.png)

</details>

<details markdown="1">
<summary>x_label_chars · 1 examples</summary>


### Sizing input: x_label_chars

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", x_label_chars=45))
```

![Sizing input: x_label_chars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_x_label_chars_changed.png)

</details>

<details markdown="1">
<summary>y_label_chars · 1 examples</summary>


### Sizing input: y_label_chars

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", y_label_chars=45))
```

![Sizing input: y_label_chars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_y_label_chars_changed.png)

</details>

<details markdown="1">
<summary>series · 1 examples</summary>


### Sizing input: series

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", series=8))
```

![Sizing input: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_series_changed.png)

</details>

<details markdown="1">
<summary>rows · 1 examples</summary>


### Sizing input: rows

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", rows=3))
```

![Sizing input: rows](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_rows_changed.png)

</details>

<details markdown="1">
<summary>cols · 1 examples</summary>


### Sizing input: cols

Change exactly one content quantity; output dimensions are bounded by the policy.

```python
print(fl.content_size("bar", cols=3))
```

![Sizing input: cols](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_cols_changed.png)

</details>

<a id="make_grid"></a>
## `fl.make_grid`

`make_grid(nrows=1, ncols=1, figsize=None, **kwargs)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>nrows · 1 examples</summary>


### Two rows

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(nrows=2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![Two rows](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_nrows_two.png)

</details>

<details markdown="1">
<summary>ncols · 1 examples</summary>


### Two columns

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(ncols=2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![Two columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_ncols_two.png)

</details>

<details markdown="1">
<summary>figsize · 2 examples</summary>


### Automatic dimensions

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(figsize=None)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![Automatic dimensions](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_figsize_auto.png)

### Explicit dimensions

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(figsize=(9,3.8))
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![Explicit dimensions](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_figsize_tuple.png)

</details>

<details markdown="1">
<summary>kwargs · 4 examples</summary>


### Keep a 2D axes array

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(nrows=1,ncols=1,squeeze=False)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0,0])
```

![Keep a 2D axes array](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_squeeze.png)

### Shared X axis

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(ncols=2,sharex=True)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![Shared X axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_sharex.png)

### Shared Y axis

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(ncols=2,sharey=True)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![Shared Y axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_sharey.png)

### Native tight layout

Additional kwargs are passed to matplotlib.pyplot.subplots; this is not a new Farinam option.

```python
fig, axes=fl.make_grid(layout='tight')
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![Native tight layout](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_layout.png)

</details>

<a id="share_legend"></a>
## `fl.share_legend`

`share_legend(fig, loc='outside lower center', ncols=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fig · 1 examples</summary>


### Share one legend

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig)
```

![Share one legend](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_fig_figure.png)

</details>

<details markdown="1">
<summary>loc · 3 examples</summary>


### Legend below

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="outside lower center")
```

![Legend below](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_lower.png)

### Legend above

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="outside upper center")
```

![Legend above](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_upper.png)

### Native legend position

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="upper right")
```

![Native legend position](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_inside.png)

</details>

<details markdown="1">
<summary>ncols · 3 examples</summary>


### One legend column

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=1)
```

![One legend column](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_one.png)

### Two legend columns

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=2)
```

![Two legend columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_two.png)

### Automatic legend columns

Run this cell and inspect the actual result.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=None)
```

![Automatic legend columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_auto.png)

</details>

<a id="clean_pairplot"></a>
## `fl.clean_pairplot`

`clean_pairplot(df, vars=None, hue=None, corner=True, **kwargs)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>df · 1 examples</summary>


### Source DataFrame

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab)
```

![Source DataFrame](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_df_frame.png)

</details>

<details markdown="1">
<summary>vars · 3 examples</summary>


### Numeric columns automatically

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, vars=None)
```

![Numeric columns automatically](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_auto.png)

### Select columns

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, vars=["revenue","visits"])
```

![Select columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_list.png)

### Tuple of columns

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, vars=("visits","revenue"))
```

![Tuple of columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_tuple.png)

</details>

<details markdown="1">
<summary>hue · 2 examples</summary>


### Group by hue

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, hue="category")
```

![Group by hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_hue_category.png)

### No hue

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, hue=None)
```

![No hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_hue_none.png)

</details>

<details markdown="1">
<summary>corner · 2 examples</summary>


### Lower triangle

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, corner=True)
```

![Lower triangle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_corner_true.png)

### Full pair matrix

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, corner=False)
```

![Full pair matrix](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_corner_false.png)

</details>

<details markdown="1">
<summary>kwargs · 2 examples</summary>


### Density diagonal

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, diag_kind="kde")
```

![Density diagonal](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_kwargs_diag.png)

### Panel height

Run this cell and inspect the actual result.

```python
fl.clean_pairplot(ab, height=2.1)
```

![Panel height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_kwargs_height.png)

</details>

<a id="show"></a>
## `fl.show`

`show(data: pandas.core.frame.DataFrame, x=None, y=None, hue=None, **options)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>data · 2 examples</summary>


### Automatic overview

Run this cell and inspect the actual result.

```python
fl.show(df[["category","revenue","visits"]])
```

![Automatic overview](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_data_overview.png)

### Overview with missing data

Run this cell and inspect the actual result.

```python
fl.show(df[["category","revenue","visits"]].assign(visits=df.visits.mask(df.index<8)))
```

![Overview with missing data](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_data_missing.png)

</details>

<details markdown="1">
<summary>x · 7 examples</summary>


### Numeric X → histogram

Run this cell and inspect the actual result.

```python
fl.show(df, x="revenue")
```

![Numeric X → histogram](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_numeric.png)

### Category X → count

Run this cell and inspect the actual result.

```python
fl.show(df, x="category")
```

![Category X → count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_category.png)

### Date + number → line

Run this cell and inspect the actual result.

```python
fl.show(trend, x="date", y="sales_k")
```

![Date + number → line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_datetime.png)

### Category + metric → bar

Run this cell and inspect the actual result.

```python
fl.show(df, x="category", y="revenue")
```

![Category + metric → bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_category_metric.png)

### Two categories → grouped count

Run this cell and inspect the actual result.

```python
fl.show(grouped, x="category", y="year")
```

![Two categories → grouped count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_two_categories.png)

### X feature list

Run this cell and inspect the actual result.

```python
fl.show(df, x=["revenue","visits"])
```

![X feature list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_list.png)

### X feature tuple

Run this cell and inspect the actual result.

```python
fl.show(df, x=("revenue","visits"))
```

![X feature tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_tuple.png)

</details>

<details markdown="1">
<summary>y · 5 examples</summary>


### Numeric Y → horizontal histogram

Run this cell and inspect the actual result.

```python
fl.show(df, y="revenue")
```

![Numeric Y → horizontal histogram](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_numeric.png)

### Category Y → count

Run this cell and inspect the actual result.

```python
fl.show(df, y="category")
```

![Category Y → count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_category.png)

### Two numbers → scatter

Run this cell and inspect the actual result.

```python
fl.show(df, x="visits", y="revenue")
```

![Two numbers → scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_numeric_pair.png)

### Metric + category → horizontal bar

Run this cell and inspect the actual result.

```python
fl.show(df, x="revenue", y="category")
```

![Metric + category → horizontal bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_category_metric.png)

### Y feature list

Run this cell and inspect the actual result.

```python
fl.show(df, x="category", y=["revenue","visits"])
```

![Y feature list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_list.png)

</details>

<details markdown="1">
<summary>hue · 2 examples</summary>


### Grouped line

Run this cell and inspect the actual result.

```python
fl.show(trend, x="date", y="sales_k", hue="region")
```

![Grouped line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_hue_category.png)

### No hue

Run this cell and inspect the actual result.

```python
fl.show(df, x="visits", y="revenue", hue=None)
```

![No hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_hue_none.png)

</details>

<details markdown="1">
<summary>options · 3 examples</summary>


### Forward native bins

Run this cell and inspect the actual result.

```python
fl.show(df, x="revenue", bins=7)
```

![Forward native bins](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_bins.png)

### Forward Farinam title

Run this cell and inspect the actual result.

```python
fl.show(df, x="category", y="revenue", title="auto")
```

![Forward Farinam title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_title.png)

### Forward a target axis

Run this cell and inspect the actual result.

```python
fig, ax=plt.subplots()
fl.show(df, x="revenue", ax=ax)
```

![Forward a target axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_ax.png)

</details>

<a id="polish"></a>
## `fl.polish`

`polish(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure, *, kind: str | None = None, **options)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>ax_or_fig · 2 examples</summary>


### Polish native axis

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax)
```

![Polish native axis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ax_or_fig_axis.png)

### Polish a Figure

The helper iterates all axes; automatic kind inference may need explicit correction for ambiguous geometry.

```python
fig, axes=plt.subplots(1,2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
sns.histplot(data=df,x='revenue',ax=axes[1])
fl.polish(fig)
```

![Polish a Figure](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ax_or_fig_figure.png)

</details>

<details markdown="1">
<summary>kind · 12 examples</summary>


### Explicit kind: bar

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="bar")
```

![Explicit kind: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_bar.png)

### Explicit kind: count

Run this cell and inspect the actual result.

```python
ax = sns.countplot(data=df, x="category")
fl.polish(ax, kind="count")
```

![Explicit kind: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_count.png)

### Explicit kind: hist

Run this cell and inspect the actual result.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.polish(ax, kind="hist")
```

![Explicit kind: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_hist.png)

### Explicit kind: line

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, kind="line")
```

![Explicit kind: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_line.png)

### Explicit kind: density

Run this cell and inspect the actual result.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.polish(ax, kind="density")
```

![Explicit kind: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_density.png)

### Explicit kind: point

Run this cell and inspect the actual result.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="point")
```

![Explicit kind: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_point.png)

### Explicit kind: scatter

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, kind="scatter")
```

![Explicit kind: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_scatter.png)

### Explicit kind: categorical

Run this cell and inspect the actual result.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
fl.polish(ax, kind="categorical")
```

![Explicit kind: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_categorical.png)

### Explicit kind: box

Run this cell and inspect the actual result.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fl.polish(ax, kind="box")
```

![Explicit kind: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_box.png)

### Explicit kind: heatmap

Run this cell and inspect the actual result.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
fl.polish(ax, kind="heatmap")
```

![Explicit kind: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_heatmap.png)

### Explicit kind: ecdf

Run this cell and inspect the actual result.

```python
ax = sns.ecdfplot(data=df, x="revenue")
fl.polish(ax, kind="ecdf")
```

![Explicit kind: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_ecdf.png)

### Infer chart kind

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind=None)
```

![Infer chart kind](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_auto.png)

</details>

<details markdown="1">
<summary>unit · 1 examples</summary>


### Display dollars

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, unit="$")
```

![Display dollars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_unit_currency.png)

</details>

<details markdown="1">
<summary>title · 4 examples</summary>


### Automatic title

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title="auto")
```

![Automatic title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_auto.png)

### Automatic title (True)

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title=True)
```

![Automatic title (True)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_true.png)

### Custom title

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title="Revenue")
```

![Custom title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_text.png)

### No generated title

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title=False)
```

![No generated title](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_false.png)

</details>

<details markdown="1">
<summary>subtitle · 1 examples</summary>


### Subtitle

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, subtitle="Mean revenue")
```

![Subtitle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_subtitle_text.png)

</details>

<details markdown="1">
<summary>source · 1 examples</summary>


### Source

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, source="ERP 2026")
```

![Source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_source_text.png)

</details>

<details markdown="1">
<summary>ref · 6 examples</summary>


### Numeric reference

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref=65000)
```

![Numeric reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_number.png)

### Mean reference

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref="mean")
```

![Mean reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_mean.png)

### Median reference

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref="median")
```

![Median reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_median.png)

### Named references

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref={"Target":65000, "Median":"median"})
```

![Named references](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_dict.png)

### Date reference

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, ref="2026-06-01")
```

![Date reference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_date.png)

### Date span

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, ref={"Promo":("2026-06-01","2026-09-01")})
```

![Date span](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_span.png)

</details>

<details markdown="1">
<summary>stats · 2 examples</summary>


### Scatter correlation

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, stats=True)
```

![Scatter correlation](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_stats_true.png)

### No statistics overlay

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, stats=False)
```

![No statistics overlay](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_stats_false.png)

</details>

<details markdown="1">
<summary>pct · 2 examples</summary>


### Share of displayed total

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, pct=True)
```

![Share of displayed total](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_true.png)

### No share overlay

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, pct=False)
```

![No share overlay](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_false.png)

</details>

<details markdown="1">
<summary>pct_change · 2 examples</summary>


### First-to-last change

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, pct_change=True)
```

![First-to-last change](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_change_true.png)

### No percent change

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, pct_change=False)
```

![No percent change](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_change_false.png)

</details>

<details markdown="1">
<summary>diff · 2 examples</summary>


### Grouped differences

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
fl.polish(ax, diff=True)
```

![Grouped differences](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_diff_true.png)

### No group difference

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
fl.polish(ax, diff=False)
```

![No group difference](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_diff_false.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 examples</summary>


### Automatic direct labels

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels="auto")
```

![Automatic direct labels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_auto.png)

### Direct labels on

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels=True)
```

![Direct labels on](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_true.png)

### Direct labels off

Run this cell and inspect the actual result.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels=False)
```

![Direct labels off](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_false.png)

</details>

<details markdown="1">
<summary>max_labels · 2 examples</summary>


### Limit marks

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, max_labels=3)
```

![Limit marks](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_max_labels_limited.png)

### Zero mark budget

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, max_labels=0)
```

![Zero mark budget](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_max_labels_zero.png)

</details>

<details markdown="1">
<summary>highlight_mode · 3 examples</summary>


### Automatic emphasis

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="auto")
```

![Automatic emphasis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_auto.png)

### Focus emphasis

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="focus")
```

![Focus emphasis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_focus.png)

### Detailed emphasis

Run this cell and inspect the actual result.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="detail")
```

![Detailed emphasis](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_detail.png)

</details>

<details markdown="1">
<summary>highlights · 2 examples</summary>


### Automatic marks on

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, highlights=True)
```

![Automatic marks on](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlights_true.png)

### Automatic marks off

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, highlights=False)
```

![Automatic marks off](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlights_false.png)

</details>

<details markdown="1">
<summary>data · 1 examples</summary>


### Provide existing source

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, data=df, kind="bar")
```

![Provide existing source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_data_source.png)

</details>

<details markdown="1">
<summary>focus · 7 examples</summary>


### Focus: name

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="Electronics")
```

![Focus: name](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_name.png)

### Focus: list

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus=["Home","Electronics"])
```

![Focus: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_list.png)

### Focus: tuple

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus=("Home","Electronics"))
```

![Focus: tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_tuple.png)

### Focus: set

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus={"Home","Electronics"})
```

![Focus: set](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_set.png)

### Focus: dict

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus={"Electronics":"green","Toys":"red"})
```

![Focus: dict](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_dict.png)

### Focus: top

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="top")
```

![Focus: top](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_top.png)

### Focus: bottom

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="bottom")
```

![Focus: bottom](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_bottom.png)

</details>

<details markdown="1">
<summary>options · 1 examples</summary>


### Keyword mapping

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, **{"title":"Revenue"})
```

![Keyword mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_options_mapping.png)

</details>

<a id="use"></a>
## `fl.use`

`use(*, theme: Literal['auto', 'light', 'dark'] = 'auto', preset: str = 'clean', title: str | bool | None = None, source: str | None = None, unit: str | None = None, direct_labels: str | bool = 'auto', dpi: float = 120, pandas_options: bool = True, dual_svg: bool = False, font: str | None = None) -> farinam_lab.session.Session`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>theme · 3 examples</summary>


### theme: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(theme="auto")
print(config.theme)
```

![theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_auto.png)

### theme: "light"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(theme="light")
print(config.theme)
```

![theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_light.png)

### theme: "dark"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(theme="dark")
print(config.theme)
```

![theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_dark.png)

</details>

<details markdown="1">
<summary>preset · 4 examples</summary>


### preset: "clean"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(preset="clean")
print(config.preset)
```

![preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_clean.png)

### preset: "story"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(preset="story")
print(config.preset)
```

![preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_story.png)

### preset: "eda"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(preset="eda")
print(config.preset)
```

![preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_eda.png)

### preset: "paper"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(preset="paper")
print(config.preset)
```

![preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_paper.png)

</details>

<details markdown="1">
<summary>title · 5 examples</summary>


### title: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(title="auto")
print(config.title)
```

![title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_auto.png)

### title: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(title=True)
print(config.title)
```

![title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_true.png)

### title: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(title=False)
print(config.title)
```

![title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_false.png)

### title: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(title=None)
print(config.title)
```

![title: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_none.png)

### title: "Revenue"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(title="Revenue")
print(config.title)
```

![title: "Revenue"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_text.png)

</details>

<details markdown="1">
<summary>source · 2 examples</summary>


### source: "ERP 2026"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(source="ERP 2026")
print(config.source)
```

![source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_source_text.png)

### source: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(source=None)
print(config.source)
```

![source: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_source_none.png)

</details>

<details markdown="1">
<summary>unit · 2 examples</summary>


### unit: "$"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(unit="$")
print(config.unit)
```

![unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_unit_currency.png)

### unit: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(unit=None)
print(config.unit)
```

![unit: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_unit_none.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 examples</summary>


### direct_labels: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(direct_labels="auto")
print(config.direct_labels)
```

![direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_auto.png)

### direct_labels: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(direct_labels=True)
print(config.direct_labels)
```

![direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_true.png)

### direct_labels: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(direct_labels=False)
print(config.direct_labels)
```

![direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_false.png)

</details>

<details markdown="1">
<summary>dpi · 1 examples</summary>


### dpi: 180

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(dpi=180)
print(config.dpi)
```

![dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 examples</summary>


### pandas_options: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(pandas_options=True)
print(config.pandas_options)
```

![pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_pandas_options_true.png)

### pandas_options: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(pandas_options=False)
print(config.pandas_options)
```

![pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 examples</summary>


### dual_svg: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(dual_svg=True)
print(config.dual_svg)
```

![dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dual_svg_true.png)

### dual_svg: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(dual_svg=False)
print(config.dual_svg)
```

![dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 examples</summary>


### font: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(font=None)
print(config.font)
```

![font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_font_auto.png)

### font: "DejaVu Sans"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
config=fl.use(font="DejaVu Sans")
print(config.font)
```

![font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_font_custom.png)

</details>

<a id="style"></a>
## `fl.style`

`style(**changes: Any) -> Iterator[farinam_lab.session.Session]`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>theme · 3 examples</summary>


### theme: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(theme="auto") as config:
    print(config.theme)
```

![theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_auto.png)

### theme: "light"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(theme="light") as config:
    print(config.theme)
```

![theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_light.png)

### theme: "dark"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(theme="dark") as config:
    print(config.theme)
```

![theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_dark.png)

</details>

<details markdown="1">
<summary>preset · 4 examples</summary>


### preset: "clean"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(preset="clean") as config:
    print(config.preset)
```

![preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_clean.png)

### preset: "story"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(preset="story") as config:
    print(config.preset)
```

![preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_story.png)

### preset: "eda"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(preset="eda") as config:
    print(config.preset)
```

![preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_eda.png)

### preset: "paper"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(preset="paper") as config:
    print(config.preset)
```

![preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_paper.png)

</details>

<details markdown="1">
<summary>title · 5 examples</summary>


### title: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(title="auto") as config:
    print(config.title)
```

![title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_auto.png)

### title: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(title=True) as config:
    print(config.title)
```

![title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_true.png)

### title: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(title=False) as config:
    print(config.title)
```

![title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_false.png)

### title: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(title=None) as config:
    print(config.title)
```

![title: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_none.png)

### title: "Revenue"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(title="Revenue") as config:
    print(config.title)
```

![title: "Revenue"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_text.png)

</details>

<details markdown="1">
<summary>source · 2 examples</summary>


### source: "ERP 2026"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(source="ERP 2026") as config:
    print(config.source)
```

![source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_source_text.png)

### source: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(source=None) as config:
    print(config.source)
```

![source: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_source_none.png)

</details>

<details markdown="1">
<summary>unit · 2 examples</summary>


### unit: "$"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(unit="$") as config:
    print(config.unit)
```

![unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_unit_currency.png)

### unit: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(unit=None) as config:
    print(config.unit)
```

![unit: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_unit_none.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 examples</summary>


### direct_labels: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(direct_labels="auto") as config:
    print(config.direct_labels)
```

![direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_auto.png)

### direct_labels: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(direct_labels=True) as config:
    print(config.direct_labels)
```

![direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_true.png)

### direct_labels: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(direct_labels=False) as config:
    print(config.direct_labels)
```

![direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_false.png)

</details>

<details markdown="1">
<summary>dpi · 1 examples</summary>


### dpi: 180

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(dpi=180) as config:
    print(config.dpi)
```

![dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 examples</summary>


### pandas_options: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(pandas_options=True) as config:
    print(config.pandas_options)
```

![pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_pandas_options_true.png)

### pandas_options: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(pandas_options=False) as config:
    print(config.pandas_options)
```

![pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 examples</summary>


### dual_svg: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(dual_svg=True) as config:
    print(config.dual_svg)
```

![dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dual_svg_true.png)

### dual_svg: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(dual_svg=False) as config:
    print(config.dual_svg)
```

![dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 examples</summary>


### font: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(font=None) as config:
    print(config.font)
```

![font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_font_auto.png)

### font: "DejaVu Sans"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
with fl.style(font="DejaVu Sans") as config:
    print(config.font)
```

![font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_font_custom.png)

</details>

<details markdown="1">
<summary>changes · 1 examples</summary>


### Temporary keyword mapping

Run this cell and inspect the actual result.

```python
with fl.style(**{"theme":"dark"}) as config:
    print(config.theme)
```

![Temporary keyword mapping](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_changes_mapping.png)

</details>

<a id="setup_notebook"></a>
## `fl.setup_notebook`

`setup_notebook(dpi=120, *, pandas_options=True, theme='auto', dual_svg=True, font=None)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>theme · 3 examples</summary>


### theme: "auto"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(theme="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_auto.png)

### theme: "light"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(theme="light")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_light.png)

### theme: "dark"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(theme="dark")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_dark.png)

</details>

<details markdown="1">
<summary>dpi · 1 examples</summary>


### dpi: 180

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(dpi=180)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 examples</summary>


### pandas_options: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(pandas_options=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_pandas_options_true.png)

### pandas_options: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(pandas_options=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 examples</summary>


### dual_svg: True

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(dual_svg=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dual_svg_true.png)

### dual_svg: False

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(dual_svg=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 examples</summary>


### font: None

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(font=None)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_font_auto.png)

### font: "DejaVu Sans"

The option is applied to the session; style restores previous state on exit. Some display options depend on the notebook frontend.

```python
fl.setup_notebook(font="DejaVu Sans")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_font_custom.png)

</details>

<a id="reset"></a>
## `fl.reset`

`reset() -> None`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>state · 1 examples</summary>


### Reset session defaults

Run this cell and inspect the actual result.

```python
fl.use(theme="dark")
fl.reset()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![Reset session defaults](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_state_session.png)

</details>

<a id="reset_notebook"></a>
## `fl.reset_notebook`

`reset_notebook()`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>state · 1 examples</summary>


### Reset legacy notebook defaults

Run this cell and inspect the actual result.

```python
fl.setup_notebook(theme="dark")
fl.reset_notebook()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![Reset legacy notebook defaults](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_notebook_state_theme.png)

</details>

<a id="grid"></a>
## `fl.grid`

`grid(*args, rows=None, cols=None, row=None, col=None, share_x=False, share_y=False, size='auto')`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>args · 3 examples</summary>


### Three panels

Run this cell and inspect the actual result.

```python
g=fl.grid(3)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Three panels](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_count.png)

### Rows and columns

Run this cell and inspect the actual result.

```python
g=fl.grid(2, 2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2, 1))
g.fl.setup()
```

![Rows and columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_pair.png)

### Mosaic pattern

Run this cell and inspect the actual result.

```python
g=fl.grid("AB / CC")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g("C"))
g.fl.setup()
```

![Mosaic pattern](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_mosaic.png)

</details>

<details markdown="1">
<summary>rows · 1 examples</summary>


### Plural rows

Run this cell and inspect the actual result.

```python
g=fl.grid(rows=2, cols=1)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2, 1))
g.fl.setup()
```

![Plural rows](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_rows_plural.png)

</details>

<details markdown="1">
<summary>cols · 1 examples</summary>


### Plural columns

Run this cell and inspect the actual result.

```python
g=fl.grid(rows=1, cols=2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1,2))
g.fl.setup()
```

![Plural columns](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_cols_plural.png)

</details>

<details markdown="1">
<summary>row · 1 examples</summary>


### Singular row

Run this cell and inspect the actual result.

```python
g=fl.grid(row=2, col=1)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2,1))
g.fl.setup()
```

![Singular row](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_row_singular.png)

</details>

<details markdown="1">
<summary>col · 1 examples</summary>


### Singular col

Run this cell and inspect the actual result.

```python
g=fl.grid(row=1, col=2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1,2))
g.fl.setup()
```

![Singular col](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_col_singular.png)

</details>

<details markdown="1">
<summary>share_x · 2 examples</summary>


### Shared X

Run this cell and inspect the actual result.

```python
g=fl.grid(1,2, share_x=True)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![Shared X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_x_true.png)

### Independent X

Run this cell and inspect the actual result.

```python
g=fl.grid(1,2, share_x=False)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![Independent X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_x_false.png)

</details>

<details markdown="1">
<summary>share_y · 2 examples</summary>


### Shared Y

Run this cell and inspect the actual result.

```python
g=fl.grid(1,2, share_y=True)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![Shared Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_y_true.png)

### Independent Y

Run this cell and inspect the actual result.

```python
g=fl.grid(1,2, share_y=False)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![Independent Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_y_false.png)

</details>

<details markdown="1">
<summary>size · 9 examples</summary>


### Grid size: "auto"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="auto")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_auto.png)

### Grid size: None

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size=None)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_none.png)

### Grid size: "small"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="small")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "small"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_small.png)

### Grid size: "medium"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="medium")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "medium"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_medium.png)

### Grid size: "wide"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="wide")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "wide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_wide.png)

### Grid size: "tall"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="tall")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "tall"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_tall.png)

### Grid size: "square"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="square")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "square"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_square.png)

### Grid size: "slide"

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size="slide")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_slide.png)

### Grid size: (9,4)

Run this cell and inspect the actual result.

```python
g=fl.grid(1, size=(9,4))
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![Grid size: (9,4)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_tuple.png)

</details>

<a id="save"></a>
## `fl.save`

`save(fig: matplotlib.figure.Figure, path: str | pathlib._local.Path, *, preset: str | None = None, theme: str = 'current', dpi: float | None = None) -> pathlib._local.Path`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fig · 1 examples</summary>


### Native Figure

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png")
```

![Native Figure](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_fig_figure.png)

</details>

<details markdown="1">
<summary>path · 4 examples</summary>


### String file path

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png")
```

![String file path](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_string.png)

### Path object

Run this cell and inspect the actual result.

```python
from pathlib import Path
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, Path("slide.png"))
```

![Path object](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_pathlib.png)

### Export PDF

This is the actual saved file name and byte size; it is not a screenshot of the document.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
p=fl.save(ax.figure, "chart.pdf")
print(p.name, p.stat().st_size, "bytes")
```

![Export PDF](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_pdf.png)

### Export SVG

This is the actual saved file name and byte size; it is not a screenshot of the document.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
p=fl.save(ax.figure, "chart.svg")
print(p.name, p.stat().st_size, "bytes")
```

![Export SVG](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_svg.png)

</details>

<details markdown="1">
<summary>preset · 4 examples</summary>


### Original dimensions

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset=None)
```

![Original dimensions](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_none.png)

### Slide preset

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="slide")
```

![Slide preset](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_slide.png)

### Paper preset

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="paper")
```

![Paper preset](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_paper.png)

### Social preset

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="social")
```

![Social preset](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_social.png)

</details>

<details markdown="1">
<summary>theme · 3 examples</summary>


### Current theme

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="current")
```

![Current theme](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_current.png)

### Light export

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="light")
```

![Light export](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_light.png)

### Dark export

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="dark")
```

![Dark export](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_dark.png)

</details>

<details markdown="1">
<summary>dpi · 2 examples</summary>


### Default DPI

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", dpi=None)
```

![Default DPI](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_dpi_default.png)

### Custom DPI

Run this cell and inspect the actual result.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", dpi=180)
```

![Custom DPI](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_dpi_custom.png)

</details>

<a id="mark_plotly"></a>
## `fl.mark_plotly`

`mark_plotly(fig, *, max_labels=12, role=None, ecdfnorm='probability', highlight_mode=None, exclude=())`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fig · 1 examples</summary>


### Mark a native Plotly figure

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig)
fig
```

![Mark a native Plotly figure](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_fig_native.png)

</details>

<details markdown="1">
<summary>max_labels · 3 examples</summary>


### Figure-wide budget: 0

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=0)
fig
```

![Figure-wide budget: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_0.png)

### Figure-wide budget: 2

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=2)
fig
```

![Figure-wide budget: 2](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_2.png)

### Figure-wide budget: 12

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=12)
fig
```

![Figure-wide budget: 12](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_12.png)

</details>

<details markdown="1">
<summary>highlight_mode · 4 examples</summary>


### Highlight: auto

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="auto")
fig
```

![Highlight: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_auto.png)

### Highlight: focus

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="focus")
fig
```

![Highlight: focus](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_focus.png)

### Highlight: detail

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="detail")
fig
```

![Highlight: detail](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_detail.png)

### Keep current highlight mode

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode=None)
fig
```

![Keep current highlight mode](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_none.png)

</details>

<details markdown="1">
<summary>role · 4 examples</summary>


### Infer native role

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, role=None)
fig
```

![Infer native role](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_auto.png)

### Explicit scatter role

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, role="scatter")
fig
```

![Explicit scatter role](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_scatter.png)

### Area geometry

Area traces do not get invented raw-point marks.

```python
import plotly.express as px
fig=px.area(trend[trend.region=="North"],x="date",y="sales_k")
fl.mark_plotly(fig, role="area")
fig
```

![Area geometry](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_area.png)

### Explicit ECDF role

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue")
fl.mark_plotly(fig, role="ecdf")
fig
```

![Explicit ECDF role](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_ecdf.png)

</details>

<details markdown="1">
<summary>ecdfnorm · 3 examples</summary>


### ECDF normalization: probability

Match the normalization already used in the native Plotly ECDF.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm="probability")
fl.mark_plotly(fig, role="ecdf", ecdfnorm="probability")
fig
```

![ECDF normalization: probability](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_probability.png)

### ECDF normalization: percent

Match the normalization already used in the native Plotly ECDF.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm="percent")
fl.mark_plotly(fig, role="ecdf", ecdfnorm="percent")
fig
```

![ECDF normalization: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_percent.png)

### ECDF normalization: count

Match the normalization already used in the native Plotly ECDF.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm=None)
fl.mark_plotly(fig, role="ecdf", ecdfnorm="count")
fig
```

![ECDF normalization: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_count.png)

</details>

<details markdown="1">
<summary>exclude · 2 examples</summary>


### No excluded points

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig, exclude=())
fig
```

![No excluded points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_exclude_empty.png)

### Exclude one exact trace point

An exclusion key is (id(trace), x, y), with numeric coordinates normalized to floats. IDs are local to the figure.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig, exclude={(id(fig.data[0]), "Electronics", float(s.loc["Electronics"]))})
fig
```

![Exclude one exact trace point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_exclude_point.png)

</details>

<a id="get_plotly_report"></a>
## `fl.get_plotly_report`

`get_plotly_report(fig)`

Expand each argument separately and compare its output with the baseline.

<details markdown="1">
<summary>fig · 2 examples</summary>


### Read actual Plotly mark report

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig)
fl.get_plotly_report(fig)
```

![Read actual Plotly mark report](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_plotly_report_fig_native.png)

### Report before marking

Run this cell and inspect the actual result.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.get_plotly_report(fig)
```

![Report before marking](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_plotly_report_fig_empty.png)

</details>

## `fl.at`

### Add a row

Count rows and columns from 1. Run both plots in the same cell.

```python
fl.setup()
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=fl.at(1, 1))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=fl.at(2, 1))
plt.show()
```

![Add a row](images/tutorial/variants/h_at_row_expand.png)

### Add a column

Count rows and columns from 1. Run both plots in the same cell.

```python
fl.setup()
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=fl.at(1, 1))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=fl.at(1, 2))
plt.show()
```

![Add a column](images/tutorial/variants/h_at_col_expand.png)
