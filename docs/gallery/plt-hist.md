# Matplotlib histogram

Peak bin uses the rendered bin height.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.hist(df.price, bins=12)
```

## Output

![Matplotlib histogram](../assets/charts/plt-hist.png)

## Parameters

`plt.hist` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.hist.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `bins` | `None` |
| `range` | `None` |
| `density` | `False` |
| `weights` | `None` |
| `cumulative` | `False` |
| `bottom` | `None` |
| `histtype` | `'bar'` |
| `align` | `'mid'` |
| `orientation` | `'vertical'` |
| `rwidth` | `None` |
| `log` | `False` |
| `color` | `None` |
| `label` | `None` |
| `stacked` | `False` |
| `data` | `None` |
| `kwargs` | `required` |
