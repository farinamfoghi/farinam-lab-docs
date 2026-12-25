# Compare relationships in facets

Each panel has its own mark budget and native FacetGrid.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.relplot(data=df, x="visits", y="sales", col="channel", hue="region", kind="scatter", height=3.4)
```

## Output

![Compare relationships in facets](../assets/charts/sns-relplot.png)

## Parameters

`sns.relplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.relplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `size` | `None` |
| `style` | `None` |
| `units` | `None` |
| `weights` | `None` |
| `row` | `None` |
| `col` | `None` |
| `col_wrap` | `None` |
| `row_order` | `None` |
| `col_order` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `sizes` | `None` |
| `size_order` | `None` |
| `size_norm` | `None` |
| `markers` | `None` |
| `dashes` | `None` |
| `style_order` | `None` |
| `legend` | `'auto'` |
| `kind` | `'scatter'` |
| `height` | `5` |
| `aspect` | `1` |
| `facet_kws` | `None` |
| `kwargs` | `required` |
