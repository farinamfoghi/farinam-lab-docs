# Matplotlib horizontal interval

Shaded interval remains native.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.fill_betweenx(range(4), paired.before, paired.after, alpha=.35)
```

## Output

![Matplotlib horizontal interval](../assets/charts/plt-fill_betweenx.png)

## Parameters

`plt.fill_betweenx` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.fill_betweenx.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `y` | `required` |
| `x1` | `required` |
| `x2` | `0` |
| `where` | `None` |
| `step` | `None` |
| `interpolate` | `False` |
| `data` | `None` |
| `kwargs` | `required` |
