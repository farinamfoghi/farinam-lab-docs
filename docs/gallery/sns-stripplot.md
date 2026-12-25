# Show raw grouped observations

Jitter separates overlapping observations without changing the metric.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.stripplot(data=df, x="region", y="sales", hue="channel", dodge=True, jitter=.2, alpha=.7)
```

## Output

![Show raw grouped observations](../assets/charts/sns-stripplot.png)

## Parameters

`sns.stripplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.stripplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `jitter` | `True` |
| `dodge` | `False` |
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `size` | `5` |
| `edgecolor` | `<default>` |
| `linewidth` | `0` |
| `hue_norm` | `None` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `ax` | `None` |
| `kwargs` | `required` |
