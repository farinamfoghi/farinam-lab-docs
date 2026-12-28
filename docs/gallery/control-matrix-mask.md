# Mask redundant heatmap cells

> For the current native heatmap workflow, import Farinam Lab first and use `sns.heatmap(matrix).fl.setup(mask_upper=True)` or `fl.corr(df, method="spearman", triangle="lower")`. See [executed correlation examples](../guides/analysis-workflows.md).


Only the lower triangle and diagonal remain.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.heatmap(corr,mask_upper=True,center=0,cmap="vlag",title="auto")
```

## Output

![Mask redundant heatmap cells](../assets/charts/control-matrix-mask.png)
