# Matplotlib color mesh

Native mesh geometry and sizing.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.pcolormesh(corr, cmap="coolwarm", vmin=-1, vmax=1)
```

## Output

![Matplotlib color mesh](../assets/charts/plt-pcolormesh.png)

## Parameters

`plt.pcolormesh` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pcolormesh.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `args` | `required` |
| `alpha` | `None` |
| `norm` | `None` |
| `cmap` | `None` |
| `vmin` | `None` |
| `vmax` | `None` |
| `colorizer` | `None` |
| `shading` | `None` |
| `antialiased` | `False` |
| `data` | `None` |
| `kwargs` | `required` |
