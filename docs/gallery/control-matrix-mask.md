# Mask redundant heatmap cells

Only the lower triangle and diagonal remain.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.heatmap(corr,mask_upper=True,center=0,cmap="vlag",title="auto")
```

## Output

![Mask redundant heatmap cells](../assets/charts/control-matrix-mask.png)
