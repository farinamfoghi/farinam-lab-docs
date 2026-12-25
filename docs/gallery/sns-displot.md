# Compare distributions in facets

Facet histograms show native bins with supported semantic annotations.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.displot(data=df, x="price", col="channel", kind="hist", bins=10, height=3.4)
```

## Output

![Compare distributions in facets](../assets/charts/sns-displot.png)

## Parameters

`sns.displot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.displot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `row` | `None` |
| `col` | `None` |
| `weights` | `None` |
| `kind` | `'hist'` |
| `rug` | `False` |
| `rug_kws` | `None` |
| `log_scale` | `None` |
| `legend` | `True` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `color` | `None` |
| `col_wrap` | `None` |
| `row_order` | `None` |
| `col_order` | `None` |
| `height` | `5` |
| `aspect` | `1` |
| `facet_kws` | `None` |
| `kwargs` | `required` |
