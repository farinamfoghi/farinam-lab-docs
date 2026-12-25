# Count records by category

Counts report how many matching records occur, not sums of sales.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.countplot(data=df, x="segment", hue="channel", stat="count")
```

## Output

![Count records by category](../assets/charts/sns-countplot.png)

## Parameters

`sns.countplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.countplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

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
| `hue_norm` | `None` |
| `stat` | `'count'` |
| `width` | `0.8` |
| `dodge` | `'auto'` |
| `gap` | `0` |
| `log_scale` | `None` |
| `native_scale` | `False` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `ax` | `None` |
| `kwargs` | `required` |
