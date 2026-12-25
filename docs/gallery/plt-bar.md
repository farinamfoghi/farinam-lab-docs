# Matplotlib vertical bar

Annotations use actual rectangle heights.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.bar(summary.region, summary.sales, width=.6)
```

## Output

![Matplotlib vertical bar](../assets/charts/plt-bar.png)

## Parameters

`plt.bar` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.bar.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `height` | `required` |
| `width` | `0.8` |
| `bottom` | `None` |
| `align` | `'center'` |
| `data` | `None` |
| `kwargs` | `required` |
