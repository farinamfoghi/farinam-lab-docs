# Matplotlib line

Labels derive from the displayed Line2D coordinates.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.plot(one.date, one.sales, marker="o")
```

## Output

![Matplotlib line](../assets/charts/plt-plot.png)

## Parameters

`plt.plot` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.plot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `args` | `required` |
| `scalex` | `True` |
| `scaley` | `True` |
| `data` | `None` |
| `kwargs` | `required` |
