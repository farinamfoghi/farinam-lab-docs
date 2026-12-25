# See the location of each value

Ticks locate observations; their heights are not counts.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.rugplot(data=df, x="sales", hue="channel", height=.08)
```

## Output

![See the location of each value](../assets/charts/sns-rugplot.png)

## Parameters

`sns.rugplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.rugplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `height` | `0.025` |
| `expand_margins` | `True` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `legend` | `True` |
| `ax` | `None` |
| `kwargs` | `required` |
