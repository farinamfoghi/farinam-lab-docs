# Explore several numeric features

Native PairGrid with adaptive layout; no global feature claims.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.pairplot(df, vars=["visits","sales","margin"], hue="channel", corner=True, height=2.2)
```

## Output

![Explore several numeric features](../assets/charts/sns-pairplot.png)

## Parameters

`sns.pairplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.pairplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `required` |
| `hue` | `None` |
| `hue_order` | `None` |
| `palette` | `None` |
| `vars` | `None` |
| `x_vars` | `None` |
| `y_vars` | `None` |
| `kind` | `'scatter'` |
| `diag_kind` | `'auto'` |
| `markers` | `None` |
| `height` | `2.5` |
| `aspect` | `1` |
| `corner` | `False` |
| `dropna` | `False` |
| `plot_kws` | `None` |
| `diag_kws` | `None` |
| `grid_kws` | `None` |
| `size` | `None` |
