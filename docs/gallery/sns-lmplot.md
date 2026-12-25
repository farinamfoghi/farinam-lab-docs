# Inspect separate regression fits

Each facet fits its own native model; correlation is not inferred causation.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lmplot(data=df, x="visits", y="sales", col="channel", ci=None, height=3.4)
```

## Output

![Inspect separate regression fits](../assets/charts/sns-lmplot.png)

## Parameters

`sns.lmplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.lmplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `required` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `col` | `None` |
| `row` | `None` |
| `palette` | `None` |
| `col_wrap` | `None` |
| `height` | `5` |
| `aspect` | `1` |
| `markers` | `'o'` |
| `sharex` | `None` |
| `sharey` | `None` |
| `hue_order` | `None` |
| `col_order` | `None` |
| `row_order` | `None` |
| `legend` | `True` |
| `legend_out` | `None` |
| `x_estimator` | `None` |
| `x_bins` | `None` |
| `x_ci` | `'ci'` |
| `scatter` | `True` |
| `fit_reg` | `True` |
| `ci` | `95` |
| `n_boot` | `1000` |
| `units` | `None` |
| `seed` | `None` |
| `order` | `1` |
| `logistic` | `False` |
| `lowess` | `False` |
| `robust` | `False` |
| `logx` | `False` |
| `x_partial` | `None` |
| `y_partial` | `None` |
| `truncate` | `True` |
| `x_jitter` | `None` |
| `y_jitter` | `None` |
| `scatter_kws` | `None` |
| `line_kws` | `None` |
| `facet_kws` | `None` |
