# Compare distribution shapes

Native violin geometry represents a smoothed distribution; no invented row annotations.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.violinplot(data=df, x="region", y="sales", inner="quart", cut=0, show_n=True)
```

## Output

![Compare distribution shapes](../assets/charts/sns-violinplot.png)

## Parameters

`sns.violinplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.violinplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `saturation` | `0.75` |
| `fill` | `True` |
| `inner` | `'box'` |
| `split` | `False` |
| `width` | `0.8` |
| `dodge` | `'auto'` |
| `gap` | `0` |
| `linewidth` | `None` |
| `linecolor` | `'auto'` |
| `cut` | `2` |
| `gridsize` | `100` |
| `bw_method` | `'scott'` |
| `bw_adjust` | `1` |
| `density_norm` | `'area'` |
| `common_norm` | `False` |
| `hue_norm` | `None` |
| `formatter` | `None` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `legend` | `'auto'` |
| `scale` | `<deprecated>` |
| `scale_hue` | `<deprecated>` |
| `bw` | `<deprecated>` |
| `inner_kws` | `None` |
| `ax` | `None` |
| `kwargs` | `required` |
