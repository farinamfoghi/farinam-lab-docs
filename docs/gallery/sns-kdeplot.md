# Smooth a distribution

Density is not count; the reference line is on the data axis.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.kdeplot(data=df, x="price", fill=True, bw_adjust=.9, unit="$", ref="median", title="Price density")
```

## Output

![Smooth a distribution](../assets/charts/sns-kdeplot.png)

## Parameters

`sns.kdeplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.kdeplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `weights` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `color` | `None` |
| `fill` | `None` |
| `multiple` | `'layer'` |
| `common_norm` | `True` |
| `common_grid` | `False` |
| `cumulative` | `False` |
| `bw_method` | `'scott'` |
| `bw_adjust` | `1` |
| `warn_singular` | `True` |
| `log_scale` | `None` |
| `levels` | `10` |
| `thresh` | `0.05` |
| `gridsize` | `200` |
| `cut` | `3` |
| `clip` | `None` |
| `legend` | `True` |
| `cbar` | `False` |
| `cbar_ax` | `None` |
| `cbar_kws` | `None` |
| `ax` | `None` |
| `kwargs` | `required` |
