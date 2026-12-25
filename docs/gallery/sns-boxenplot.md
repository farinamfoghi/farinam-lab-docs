# See more distribution quantiles

Native letter-value boxes summarize more quantiles; adaptive layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.boxenplot(data=df, x="region", y="sales", k_depth="proportion", show_n=True)
```

## Output

![See more distribution quantiles](../assets/charts/sns-boxenplot.png)

## Parameters

`sns.boxenplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.boxenplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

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
| `dodge` | `'auto'` |
| `width` | `0.8` |
| `gap` | `0` |
| `linewidth` | `None` |
| `linecolor` | `None` |
| `width_method` | `'exponential'` |
| `k_depth` | `'tukey'` |
| `outlier_prop` | `0.007` |
| `trust_alpha` | `0.05` |
| `showfliers` | `True` |
| `hue_norm` | `None` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `scale` | `<deprecated>` |
| `box_kws` | `None` |
| `flier_kws` | `None` |
| `line_kws` | `None` |
| `ax` | `None` |
| `kwargs` | `required` |
