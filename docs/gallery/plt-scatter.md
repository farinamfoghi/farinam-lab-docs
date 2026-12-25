# Matplotlib scatter

Automatic marks retain original plotted points.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.scatter(df.visits, df.sales, s=35, alpha=.8)
```

## Output

![Matplotlib scatter](../assets/charts/plt-scatter.png)

## Parameters

`plt.scatter` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.scatter.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `y` | `required` |
| `s` | `None` |
| `c` | `None` |
| `marker` | `None` |
| `cmap` | `None` |
| `norm` | `None` |
| `vmin` | `None` |
| `vmax` | `None` |
| `alpha` | `None` |
| `linewidths` | `None` |
| `edgecolors` | `None` |
| `colorizer` | `None` |
| `plotnonfinite` | `False` |
| `data` | `None` |
| `kwargs` | `required` |
