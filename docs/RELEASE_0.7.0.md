# Farinam Lab 0.7.0 — intelligent ranking

This version includes the [correlation and outlier upgrade](RELEASE_0.6.0.md) plus ranking on ordinary Seaborn axes. Import `farinam_lab` before calling Seaborn so named source bindings can be captured without changing how Seaborn estimates or renders data.

```python
import farinam_lab as fl
import seaborn as sns

ax = sns.barplot(data=df, x="Location", y="Rainfall", estimator="median")
ax.fl.setup(top=5, bottom=5)
```

`top` and `bottom` retain the highest or lowest N finite **rendered** bar estimates. The union is shown once, ties use native plotted order, and unused categories disappear. Original estimator, uncertainty intervals, observations and colors are preserved. In a grouped chart, the global ranking unit is a single rendered category/hue bar, not a new average across hues. The displayed category axis contains the union of selected bars. `rank_scope="within_hue"` ranks independently for each hue; `rank_scope="within_x"` ranks each x category independently. With one visible bar per category, `sort="desc"` may be combined with ranking.

```python
ax.fl.setup(top_labels=3, bottom_labels=3, highlight=True)
```

Label-only selection keeps the original data artists visible. It ranks the metric value on bars, counts, line points and scatter points. `rank_scope` also applies to labels; `within_x` ranks observations sharing the same plotted x coordinate. The label placement engine may suppress a label when there is no nonoverlapping location; manual annotations are preserved. Highlight adds accent markers and priority to selected values. Use `max_labels` to impose a smaller budget. `pct=True` calculates shares of the displayed finite nonnegative bar total.

```python
ax = sns.barplot(data=df, x="Location", y="Rainfall", hue="Crops")
ax.fl.setup(hue_include=["Rice", "Coffee"], top=5)
ax.fl.setup(hue_exclude=["Coconut"], top_hue=3, hue_rank_by="mean", top=5)
ax.fl.setup(top_hue=3, bottom_hue=2, hue_rank_by="median", top_labels=2, rank_scope="within_hue")
```

Order: explicit hue inclusion/exclusion, hue ranking, rendered category selection, annotation selection, style and layout. Hue rank uses the original named source observations grouped by hue, respecting explicit category order, never the unweighted average of previously aggregated bar heights. `hue_rank_by` accepts `mean`, `sum`, `median`, `count`; default uses the captured Seaborn estimator when recognizable, or count for countplots. Scatter or ambiguous/custom estimators require an explicit choice. If the source cannot be recovered, supply `data=df, x=..., y=..., hue=...` and `hue_rank_by`. A source changed since plotting is rejected. Numeric/continuous hue, indistinguishable legends, overlaid or stacked bars, and ambiguous uncertainty geometry are rejected rather than silently changing the meaning. Hue selection supports uniquely identifiable categorical bar, count, line and scatter series. Category `top/bottom` filtering is for ordinal categorical bar/count axes; label-only ranking also works for lines and scatter. Native-scale and Matplotlib ErrorbarContainer geometry is not compacted. `reset()` restores the original visible geometry and legend; repeated `setup` starts from the original chart.

Examples: [intelligent-ranking.ipynb](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/intelligent-ranking.ipynb).


## One-command outlier review (no widgets required)

```python
ax = sns.boxplot(data=df, x="Location", y="Temperature")
ax.fl.setup(outliers="add")   # register verified observations silently
fl.outliers()                # one real DataFrame, one row per observation
```

| Setup option | Effect |
| --- | --- |
| `outliers="add"` | Register all verified chart outliers; no table or widget is opened. |
| `outliers="view"` | Display this chart's verified outlier DataFrame. |
| `outliers="registry"` | Display the consolidated registry. |
| `outliers="summary"` | Display a dataset-level summary. |
| `outliers=None` (default) | Style the chart; prepare the report, without registering or displaying it. |

For a subset, use `ax.fl.setup(outliers="add", outlier_rows=[0, 2])` (zero-based positions from `ax.fl.outliers()`). The full phrase `outliers="add to data frame"` and the spelling alias `outlayers="add to data frame"` are accepted; the preferred spelling is `outliers="add"`. A source report must be verified before an add or view. The action never changes the original DataFrame, and `setup()` still returns the chart. The Python registry API and opt-in `outlier_actions=True` remain available for compatibility.
