# Compare a metric by category

Bars show group estimates, not individual rows. Explicitly choose the estimator.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df, x="region", y="sales", estimator="mean", errorbar=None, title="auto")
```

## Output

![Compare a metric by category](../assets/charts/sns-barplot.png)

## Parameters

`sns.barplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.barplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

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
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `saturation` | `0.75` |
| `fill` | `True` |
| `hue_norm` | `None` |
| `width` | `0.8` |
| `dodge` | `'auto'` |
| `gap` | `0` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `capsize` | `0` |
| `err_kws` | `None` |
| `ci` | `<deprecated>` |
| `errcolor` | `<deprecated>` |
| `errwidth` | `<deprecated>` |
| `ax` | `None` |
| `kwargs` | `required` |
