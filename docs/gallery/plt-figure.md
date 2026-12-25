# Create a figure

Explicit figure sizes are authoritative.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
plt.figure(figsize=(7,4))
result = plt.bar(summary.region, summary.sales)
```

## Output

![Create a figure](../assets/charts/plt-figure.png)

## Parameters

`plt.figure` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.figure.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `num` | `None` |
| `figsize` | `None` |
| `dpi` | `None` |
| `facecolor` | `None` |
| `edgecolor` | `None` |
| `frameon` | `True` |
| `FigureClass` | `<class 'matplotlib.figure.Figure'>` |
| `clear` | `False` |
| `kwargs` | `required` |
