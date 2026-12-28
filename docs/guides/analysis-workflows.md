# Hands-on analysis workflows — Farinam Lab 0.7.0

Three everyday analysis tasks: correlation, ranking and outlier review. Read the question, run the cell, then interpret the rendered output.

## Prerequisites

Use a supported Python 3.10–3.14 environment and Farinam Lab 0.7.0 or later. Restart the notebook kernel after upgrading. Run the synthetic exercises in a fresh, separate kernel so they do not add records to a working registry.

```bash
python -m pip install -U farinam-lab
```

[Executable notebook](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/analysis-workflows.ipynb) · [فارسی](analysis-workflows.fa.md)

## Practice data — run once

The examples use artificial order and sensor data. The numbers include deliberately constructed positive, negative and weak associations to demonstrate the controls, not to support a real business conclusion. Replace column names with yours. Use Farinam Lab 0.7.0 or later.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import farinam_lab as fl

sales = pd.DataFrame([
    (region, channel, month, base + offset + 10 * month)
    for region, base in zip(["North", "South", "East", "West", "Central"], [180, 90, 130, 60, 110])
    for channel, offset in [("Online", 25), ("Store", 0), ("Partner", -15)]
    for month in range(1, 5)
], columns=["Region", "Channel", "Month", "Revenue"])
sales["Cost"] = sales["Revenue"] * 0.65 + sales["Month"] * 3
sales["Units"] = (sales["Revenue"] / 12).round().astype(int)
sales["Returns"] = ((240 - sales["Revenue"]) / 25 + sales["Month"] % 3).round(1)
sales["WaitDays"] = ((sales["Region"].map({"North": 0, "South": 1, "East": 2, "West": 3, "Central": 4}) + sales["Month"]) % 4) + 1

orders = pd.DataFrame({
    "ID": [f"O{i:02d}" for i in range(1, 13)],
    "DeliveryDays": [3, 4, 4, 5, 5, 4, 3, 5, 4, 5, 3, 25],
    "Quantity": [10, 11, 12, 10, 13, 11, 12, 12, 10, 11, 13, 85],
})
sales.head()
```

The last line displays the first five synthetic observations.

## 1. Correlation — native heatmap

Keep one half of a correlation matrix because the other half repeats the same comparisons. Import Farinam Lab before plotting. Masked cells and their owned labels are hidden; the diagonal is kept. Correlation is not causation.

```python
matrix = sales[["Revenue", "Cost", "Returns", "WaitDays"]].corr(method="spearman")
ax = sns.heatmap(matrix)
ax.fl.setup(mask_upper=True)
plt.show()
```

![1. Correlation — native heatmap (1)](../images/analysis-workflows/correlation-lower-1.png)

## 2. Correlation — shortcut and alternate triangle

Use Pearson for linear association; Spearman for monotonic rank association; Kendall for concordance of ranks. Choose the coefficient for the question, not the most impressive value. The shortcut selects numeric columns automatically; select a subset yourself when needed.

```python
ax = fl.corr(sales[["Revenue", "Cost", "Returns", "WaitDays"]],
            method="pearson", triangle="upper", hide_diagonal=True)
plt.show()
```

![2. Correlation — shortcut and alternate triangle (1)](../images/analysis-workflows/correlation-upper-1.png)

## 3. Ranking — before and after

First inspect all five category estimates. Then keep the two highest and one lowest mean revenue estimates. These are rendered means, not individual order records. Seaborn's estimator remains unchanged.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(title="All regions: mean revenue")
plt.show()

ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top=2, bottom=1, title="Two highest and one lowest")
plt.show()
```

![3. Ranking — before and after (1)](../images/analysis-workflows/ranking-before-after-1.png)

![3. Ranking — before and after (2)](../images/analysis-workflows/ranking-before-after-2.png)

## 4. Ranking labels — retain all bars

Use top_labels/bottom_labels when the reader still needs to see every region. Only automatic numerical evidence is prioritized; labels may be fewer if space is limited. Do not confuse this with filtering bars.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top_labels=2, bottom_labels=1, highlight=True)
plt.show()
```

![4. Ranking labels — retain all bars (1)](../images/analysis-workflows/ranking-labels-1.png)

## 5. Hue — choose groups, then rank

Use hue_include for known groups or top_hue/bottom_hue to rank groups from the original observations. Here channels are ranked by the sum of Revenue; within_hue then selects two rendered region bars per retained channel. Group totals are not the same as averages of bar heights.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", hue="Channel", estimator="sum", errorbar=None)
ax.fl.setup(top_hue=2, hue_rank_by="sum", top=2, rank_scope="within_hue")
plt.show()

ax = sns.barplot(data=sales, x="Region", y="Revenue", hue="Channel", estimator="sum", errorbar=None)
ax.fl.setup(hue_include=["Online", "Store"], top_labels=1, rank_scope="within_hue")
plt.show()
```

![5. Hue — choose groups, then rank (1)](../images/analysis-workflows/hue-selection-1.png)

![5. Hue — choose groups, then rank (2)](../images/analysis-workflows/hue-selection-2.png)

## 6. Line chart — important labels, not removed history

Keep the entire monthly line. Highlight the highest plotted monthly estimate. Use hue selection only when the series identities and metric are unambiguous.

```python
ax = sns.lineplot(data=sales, x="Month", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top_labels=1, highlight=True)
plt.show()
```

![6. Line chart — important labels, not removed history (1)](../images/analysis-workflows/line-labels-1.png)

## 7. Outliers — register directly from a boxplot

With a named DataFrame plotted after import, the source-row report can be verified. Explicitly assigning a stable dataset ID and ID column helps link repeated analyses. Add is silent; it doesn't delete or modify any source row. A flagged value is a candidate for investigation, not necessarily an error.

```python
before = orders.copy(deep=True)
ax = sns.boxplot(data=orders, y="DeliveryDays")
ax.fl.setup(dataset_id="training-orders-v1", id_col="ID", outliers="add")
plt.show()

ax = sns.boxplot(data=orders, y="Quantity")
ax.fl.setup(dataset_id="training-orders-v1", id_col="ID", outliers="add")
plt.show()

registry = fl.outliers(dataset_id="training-orders-v1")
assert orders.equals(before)
assert len(registry) == 1
assert registry["Outlier_Count"].iloc[0] == 2
registry[["ID", "Outlier_Count", "Outlier_Columns", "Review_Status"]]
```

![7. Outliers — register directly from a boxplot (1)](../images/analysis-workflows/outlier-register-1.png)

![7. Outliers — register directly from a boxplot (2)](../images/analysis-workflows/outlier-register-2.png)

**Expected example result:** O12 appears once in the registry; Outlier_Count is 2, for DeliveryDays and Quantity.

## 8. Outliers — review, details and summary

The same observation was flagged for two variables. Inspect the details to see the individual detections, and the summary to count distinct observations and flagged variables. Review the observation based on real evidence. The example uses a synthetic review note.

```python
row = registry.iloc[0]
fl.review_outlier(row.dataset_id, row.row_key, status="Retained", notes="Synthetic practice observation")
details = fl.outliers(dataset_id="training-orders-v1", view="details")
display_columns = ["variable", "value", "direction", "Review_Status"]
print(details[display_columns].to_string(index=False))
fl.outliers(dataset_id="training-orders-v1", summary=True)
```

**Summary:** one distinct observation, two flagged variables. Retained records a decision; it does not change any source row.

## Choosing a ranking control

| Goal | Option |
|---|---|
| Keep highest or lowest rendered categories | `top=5` or `bottom=5` |
| Keep the chart and label important values | `top_labels=3, bottom_labels=2` |
| Emphasize those labels | `top_labels=3, highlight=True` |
| Include known hue groups | `hue_include=["Online", "Store"]` |
| Exclude a known group | `hue_exclude=["Partner"]` |
| Rank hue groups using source totals/means/medians/counts | `top_hue=2, hue_rank_by="sum"` or `bottom_hue=1, hue_rank_by="mean"` |
| Rank independently by hue or x | `rank_scope="within_hue"` or `rank_scope="within_x"` |

Choose Seaborn's estimator first, e.g. mean or sum. Farinam Lab does not re-estimate the bars. Use `ax.fl.reset()` or a new setup call without ranking to restore the full plot. Ties follow original plotted order; overlapping top and bottom selections are included only once.

## Quick command reference

| Command | Result |
|---|---|
| `ax.fl.setup(outliers="view")` | Show verified outliers from this chart, without registering them |
| `ax.fl.setup(outliers="add")` | Register silently; no widget |
| `ax.fl.setup(outliers="registry")` | Display the consolidated registry |
| `ax.fl.setup(outliers="summary")` | Display a registry summary |
| `ax.fl.outliers()` | Actual chart-level outlier DataFrame |
| `fl.outliers(min_count=2)` | Registered observations with at least two flagged variables |
| `ax.fl.reset()` | Restore chart appearance; does not clear the registry |

To register a subset, use `ax.fl.setup(outliers="add", outlier_rows=[0])`. The zero-based position refers to the chart outlier table, not the source index.

### Persistence and export

The registry lives in kernel memory by default. Opt into a local JSON path before analysis if persistence is needed. After a kernel restart use the same path, explicit dataset ID and stable unique ID column. CSV exports are reports, not a replacement for the source data.

```python
fl.outliers(dataset_id="training-orders-v1", export="outliers.csv")
# Optional local persistence in a fresh session:
fl.configure_outliers("my_registry.json")
```

## Boundaries and troubleshooting

- For an ordinary heatmap use correlation=False if auto-recognition would be misleading. Use correlation=True only for an actual correlation matrix. Explicit annot=False is respected.
- Category top/bottom are for ordinal bar/count charts. Use top_labels / bottom_labels for line and scatter plots.
- Global ranks individual category/hue bars; within_hue ranks per hue, within_x per x category or plotted x coordinate. Explicit hue filtering precedes hue ranking, category ranking and label selection.
- hue_rank_by accepts mean, sum, median or count. The named source must be recoverable and unchanged; recreate the plot if data changed.
- Plotly, continuous hue, stacked or ambiguous bars and unsupported uncertainty geometry are outside the new ranking support. Anonymous/wide-form boxes, transformed axes or unknown source rows may not support verified IDs.
- When the outlier source is not verified, provide data=, x=, y= and hue=/whis= where applicable, exactly matching the plotted data. No automatic cleaning is performed.

## Practice and expected outcomes

1. In section 3 show only the lowest region. Answer: bottom=1; West.
2. In section 4 label only the highest value. Answer: top_labels=1; all five bars remain.
3. Repeat either registration in section 7. Expected: one distinct observation, two flagged variables.

[API reference](../API.md) · [Release notes](../RELEASE_0.7.0.md)
