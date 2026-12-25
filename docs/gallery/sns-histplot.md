# Inspect a distribution

Bin labels describe count and the price interval. The reference line uses source prices.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.histplot(data=df, x="price", bins=12, unit="$", ref="mean", title="auto")
```

## Output

![Inspect a distribution](../assets/charts/sns-histplot.png)

## Parameters

`sns.histplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.histplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `weights` | `None` |
| `stat` | `'count'` |
| `bins` | `'auto'` |
| `binwidth` | `None` |
| `binrange` | `None` |
| `discrete` | `None` |
| `cumulative` | `False` |
| `common_bins` | `True` |
| `common_norm` | `True` |
| `multiple` | `'layer'` |
| `element` | `'bars'` |
| `fill` | `True` |
| `shrink` | `1` |
| `kde` | `False` |
| `kde_kws` | `None` |
| `line_kws` | `None` |
| `thresh` | `0` |
| `pthresh` | `None` |
| `pmax` | `None` |
| `cbar` | `False` |
| `cbar_ax` | `None` |
| `cbar_kws` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `color` | `None` |
| `log_scale` | `None` |
| `legend` | `True` |
| `ax` | `None` |
| `kwargs` | `required` |
