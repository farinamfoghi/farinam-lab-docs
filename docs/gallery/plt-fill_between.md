# Matplotlib uncertainty area

Shaded interval remains native.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.fill_between(one.date, one.sales-3, one.sales+3, alpha=.3)
```

## Output

![Matplotlib uncertainty area](../assets/charts/plt-fill_between.png)

## Parameters

`plt.fill_between` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.fill_between.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `y1` | `required` |
| `y2` | `0` |
| `where` | `None` |
| `interpolate` | `False` |
| `step` | `None` |
| `data` | `None` |
| `kwargs` | `required` |
