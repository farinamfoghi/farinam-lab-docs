# Farinam Lab in 120 seconds

> **Version 0.7.0:** [0.7.0 hands-on analysis workflows](../guides/analysis-workflows.md) — correlation heatmaps, native ranking, hue selection and the no-widget outlier registry.


## Native 0.3 API

Start with the exact native plotting function, then call the accessor. Use the [native gallery](native-gallery.md) for all new examples.

```python
import seaborn as sns
import farinam_lab as fl
nemodar = sns.barplot(data=df, x="region", y="sales")
nemodar.fl.setup()
g = fl.grid(1,2)
sns.barplot(data=df,x="region",y="sales",ax=g(1,1))
sns.histplot(data=df,x="sales",ax=g(1,2))
g.fl.setup(title="Overview")
```

![Native grid](../assets/native/grid.png)

[Native accessor reference](../reference/native-accessor.md)

--- 


**Start with familiar Python. Get a readable chart, not pages of tables.**

## 1. Install and start

```python
%pip install -U "farinam-lab[plotly,stats]"
```

In a new notebook (restart the kernel after upgrading an already imported version):

```python
from farinam_lab.notebook import *
use(theme="auto", preset="clean")
```

This prelude gives you Pandas, NumPy, Seaborn, Matplotlib, and the Farinam helpers without typing `fl.`. Prefer a namespace? Use `import farinam_lab as fl` and `fl.sns`, `fl.use`. Run the [demo data cell](data.md) to reproduce all images below; in your own notebook, substitute your DataFrame and column names.

## 2. Compare categories, rank and focus

```python
sns.barplot(data=df, x="region", y="sales", estimator="sum",
    top=2, focus={"West":"red"}, sort=True, unit="$",
    errorbar=None, title="auto")
```

![Ranked bars with a preserved focus](../assets/charts/control-top-focus.png)

**Read it:** top two, explicitly focused West, and remaining rows grouped into Other. The arrows label actual displayed values. [More bar examples](../gallery/sns-barplot.md).

## 3. Trend and tell the story

```python
sns.lineplot(data=monthly,x="date",y="sales",hue="channel",
    ref={"Launch":"2026-04-01", "Event":"2026-04-02",
         "Campaign":("2026-04-01","2026-05-01")},
    direct_labels=True,errorbar=None,title="Launch and campaign")
```

![Direct labels and date events](../assets/charts/control-date-events.png)

Add `focus=["Online","Retail"], pct_change=True` to compare selected trends. [See the change output](../gallery/control-focused-change.md).

## 4. Distribution and outliers

```python
sns.histplot(data=df,x="price",bins=12,unit="$",ref="median",title="auto")
```

![Price bins and vertical median](../assets/charts/control-density.png)

```python
ax = sns.boxplot(data=df[df.region.isin(["East","West"])],
    x="region",y="sales",id_col="order_id",show_n=True,title="auto")
```

![Boxplot with statistics and source ID](../assets/charts/sns-boxplot.png)

Use `insights(ax).to_markdown()` for verified details **only when needed**. To inspect every source outlier use `get_boxplot_report(ax).outliers`. [Boxplot reference](../gallery/sns-boxplot.md).

## 5. Try multiple features in one call

```python
sns.barplot(data=df,x=["region","channel","segment"],y="sales",title="auto",errorbar=None)
```

![Feature grid](../assets/charts/control-panels.png)

Or use `show(df)` for a bounded automatic overview, and `show(df,x="visits",y="sales")` for dtype-driven chart selection. [Overview](../gallery/helper-overview.md).

## 6. Choose the next chart

| Question | Command |
|---|---|
| How many records? | [sns.countplot](../gallery/sns-countplot.md) |
| How are values distributed? | [sns.histplot](../gallery/sns-histplot.md) / [kdeplot](../gallery/sns-kdeplot.md) / [ecdfplot](../gallery/sns-ecdfplot.md) |
| How variable are groups? | [sns.boxplot](../gallery/sns-boxplot.md) / [violinplot](../gallery/sns-violinplot.md) / [stripplot](../gallery/sns-stripplot.md) |
| What changes over time? | [sns.lineplot](../gallery/sns-lineplot.md) |
| Are variables associated? | [sns.scatterplot](../gallery/sns-scatterplot.md) / [regplot](../gallery/sns-regplot.md) / [heatmap](../gallery/sns-heatmap.md) |
| Before versus after? | [dumbbell](../gallery/helper-dumbbell.md) |
| Which categories contribute most? | [pareto](../gallery/helper-pareto.md) |
| Interactive output? | [px.bar](../gallery/px-bar.md) / [px.line](../gallery/px-line.md) |
| Existing Matplotlib figure? | [polish](../gallery/helper-polish.md) |
| Data quality or IDs? | [profile_data](../gallery/helper-profile.md) / [flag_outliers](../gallery/helper-outliers.md) |

## 7. Control the look, export and inspect

```python
use(preset="story", theme="auto")  # clean / story / eda / paper
ax = sns.barplot(data=df,x="region",y="sales",errorbar=None,max_labels=4)
report = insights(ax)
save(ax.figure, "chart.png", preset="paper", theme="light")
```

- `highlights=False`: native chart without automatic callouts.
- `ref="mean"`, `stats=True`, `pct=True`, `diff=True`: supported chart-specific analysis.
- `style_table(df)`: readable table.
- `with style(theme="dark"):` temporary theme.
- `reset()`: restore prior notebook settings.

**Next:** [Every chart and output](../gallery/index.md) · [Every Farinam control](../reference/controls.md) · [Public functions and exact signatures](../reference/functions.md).
