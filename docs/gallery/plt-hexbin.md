# Matplotlib binned scatter

Native hexagon count; no invented source row IDs.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.hexbin(df.visits, df.sales, gridsize=15, mincnt=1, cmap="Blues")
```

## Output

![Matplotlib binned scatter](../assets/charts/plt-hexbin.png)

## Parameters

`plt.hexbin` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hexbin.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `y` | `required` |
| `C` | `None` |
| `gridsize` | `100` |
| `bins` | `None` |
| `xscale` | `'linear'` |
| `yscale` | `'linear'` |
| `extent` | `None` |
| `cmap` | `None` |
| `norm` | `None` |
| `vmin` | `None` |
| `vmax` | `None` |
| `alpha` | `None` |
| `linewidths` | `None` |
| `edgecolors` | `'face'` |
| `reduce_C_function` | `<function mean at 0x105ea3cb0>` |
| `mincnt` | `None` |
| `marginals` | `False` |
| `colorizer` | `None` |
| `data` | `None` |
| `kwargs` | `required` |
