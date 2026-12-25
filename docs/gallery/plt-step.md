# Matplotlib step

Native step geometry, adaptive layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.step(one.date, one.sales, where="mid")
```

## Output

![Matplotlib step](../assets/charts/plt-step.png)

## Parameters

`plt.step` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.step.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `y` | `required` |
| `args` | `required` |
| `where` | `'pre'` |
| `data` | `None` |
| `kwargs` | `required` |
