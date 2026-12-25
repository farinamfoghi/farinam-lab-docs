# Compare categorical estimates in facets

Native FacetGrid, supported per-panel marks; axes-level extra controls are not all accepted.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.catplot(data=df, x="region", y="sales", col="channel", kind="bar", errorbar=None, height=3.4)
```

## Output

![Compare categorical estimates in facets](../assets/charts/sns-catplot.png)

## Parameters

`sns.catplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.catplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `row` | `None` |
| `col` | `None` |
| `kind` | `'strip'` |
| `estimator` | `'mean'` |
| `errorbar` | `('ci', 95)` |
| `n_boot` | `1000` |
| `seed` | `None` |
| `units` | `None` |
| `weights` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `row_order` | `None` |
| `col_order` | `None` |
| `col_wrap` | `None` |
| `height` | `5` |
| `aspect` | `1` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `hue_norm` | `None` |
| `legend` | `'auto'` |
| `legend_out` | `True` |
| `sharex` | `True` |
| `sharey` | `True` |
| `margin_titles` | `False` |
| `facet_kws` | `None` |
| `ci` | `<deprecated>` |
| `kwargs` | `required` |
