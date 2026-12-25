# Get machine-readable chart insights

insights performs a draw when needed and reports actual placement/verified IDs.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
ax=sns.boxplot(data=df,x="region",y="sales",id_col="order_id")
report=insights(ax)
structured=report.to_dict()
result=report.to_markdown()
```

## Output

```text
# Chart insights

## box
- Displayed values: 4; min: 83.395; max: 94.53; mean: 90.0513
- Lower whisker: 37.06 (table only)
- Q1: 72.373 (table only)
- Median: 94.53 · 1 outlier (no room)
- Q3: 129.928 (table only)
- Upper whisker: 142.84 (table only)
- Outlier: 220 · ID O000 (visible)
- Lower whisker: 33.1 (table only)
- Q1: 64.355 (table only)
- Median: 91.26 · 0 outliers (visible)
- Q3: 118.155 (table only)
- Upper whisker: 137.35 (table only)
- Lower whisker: 28.65 (table only)
- Q1: 60.28 (table only)
- Median: 83.395 · 0 outliers (visible)
- Q3: 103.485 (table only)
- Upper whisker: 140.06 (table only)
- Lower whisker: 24.88 (table only)
- Q1: 56.273 (table only)
- Median: 91.02 · 0 outliers (no room)
- Q3: 110.85 (table only)
- Upper whisker: 136.06 (table only)
- Verified boxplot groups: 4
- Verified source outliers: 1
```
