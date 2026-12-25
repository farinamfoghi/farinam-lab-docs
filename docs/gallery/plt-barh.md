# Matplotlib horizontal bar

Values use actual rectangle lengths.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.barh(summary.region, summary.sales)
```

## Output

![Matplotlib horizontal bar](../assets/charts/plt-barh.png)

## Parameters

`plt.barh` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.barh.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `y` | `required` |
| `width` | `required` |
| `height` | `0.8` |
| `left` | `None` |
| `align` | `'center'` |
| `data` | `None` |
| `kwargs` | `required` |
