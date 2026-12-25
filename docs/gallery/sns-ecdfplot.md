# Read cumulative proportion

At a value, the step shows the cumulative share at or below it.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.ecdfplot(data=df, x="sales", hue="channel", stat="proportion")
```

## Output

![Read cumulative proportion](../assets/charts/sns-ecdfplot.png)

## Parameters

`sns.ecdfplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.ecdfplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `weights` | `None` |
| `stat` | `'proportion'` |
| `complementary` | `False` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `log_scale` | `None` |
| `legend` | `True` |
| `ax` | `None` |
| `kwargs` | `required` |
