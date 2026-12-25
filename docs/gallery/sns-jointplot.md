# Inspect a relationship and marginals

Joint scatter and marginal distributions remain native.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.jointplot(data=df, x="visits", y="sales", kind="scatter", height=5)
```

## Output

![Inspect a relationship and marginals](../assets/charts/sns-jointplot.png)

## Parameters

`sns.jointplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.jointplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `kind` | `'scatter'` |
| `height` | `6` |
| `ratio` | `5` |
| `space` | `0.2` |
| `dropna` | `False` |
| `xlim` | `None` |
| `ylim` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `marginal_ticks` | `False` |
| `joint_kws` | `None` |
| `marginal_kws` | `None` |
| `kwargs` | `required` |
