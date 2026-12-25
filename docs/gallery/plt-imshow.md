# Matplotlib image matrix

Native image geometry and sizing.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
```

## Output

![Matplotlib image matrix](../assets/charts/plt-imshow.png)

## Parameters

`plt.imshow` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.imshow.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `X` | `required` |
| `cmap` | `None` |
| `norm` | `None` |
| `aspect` | `None` |
| `interpolation` | `None` |
| `alpha` | `None` |
| `vmin` | `None` |
| `vmax` | `None` |
| `colorizer` | `None` |
| `origin` | `None` |
| `extent` | `None` |
| `interpolation_stage` | `None` |
| `filternorm` | `True` |
| `filterrad` | `4.0` |
| `resample` | `None` |
| `url` | `None` |
| `data` | `None` |
| `kwargs` | `required` |
