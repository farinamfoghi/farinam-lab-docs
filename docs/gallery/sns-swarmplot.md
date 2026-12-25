# Separate grouped observations

Swarm positions avoid point overlap where space permits.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.swarmplot(data=df.head(32), x="region", y="sales", hue="channel", dodge=True, size=4)
```

## Output

![Separate grouped observations](../assets/charts/sns-swarmplot.png)

## Parameters

`sns.swarmplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.swarmplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `dodge` | `False` |
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `size` | `5` |
| `edgecolor` | `None` |
| `linewidth` | `0` |
| `hue_norm` | `None` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `warn_thresh` | `0.05` |
| `ax` | `None` |
| `kwargs` | `required` |
