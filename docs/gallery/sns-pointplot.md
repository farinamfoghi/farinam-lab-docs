# Compare estimates with uncertainty

The points are estimates; SD describes dispersion, not a confidence interval.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.pointplot(data=df, x="region", y="sales", hue="channel", errorbar="sd", markers=["o","s"], dodge=.3)
```

## Output

![Compare estimates with uncertainty](../assets/charts/sns-pointplot.png)

## Parameters

`sns.pointplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.pointplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `estimator` | `'mean'` |
| `errorbar` | `('ci', 95)` |
| `n_boot` | `1000` |
| `seed` | `None` |
| `units` | `None` |
| `weights` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `hue_norm` | `None` |
| `markers` | `<default>` |
| `linestyles` | `<default>` |
| `dodge` | `False` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `orient` | `None` |
| `capsize` | `0` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `err_kws` | `None` |
| `ci` | `<deprecated>` |
| `errwidth` | `<deprecated>` |
| `join` | `<deprecated>` |
| `scale` | `<deprecated>` |
| `ax` | `None` |
| `kwargs` | `required` |
