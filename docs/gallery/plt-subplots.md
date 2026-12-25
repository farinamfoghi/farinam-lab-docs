# Create multiple axes

Use axes explicitly for multiple panels.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
fig, axes = plt.subplots(1,2,figsize=(10,4))
sns.histplot(data=df,x="sales",ax=axes[0])
sns.scatterplot(data=df,x="visits",y="sales",ax=axes[1])
result = fig
```

## Output

![Create multiple axes](../assets/charts/plt-subplots.png)

## Parameters

`plt.subplots` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.subplots.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `nrows` | `1` |
| `ncols` | `1` |
| `sharex` | `False` |
| `sharey` | `False` |
| `squeeze` | `True` |
| `width_ratios` | `None` |
| `height_ratios` | `None` |
| `subplot_kw` | `None` |
| `gridspec_kw` | `None` |
| `fig_kw` | `required` |
