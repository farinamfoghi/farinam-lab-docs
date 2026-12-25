# Explore numeric association

Points are observations; correlation measures association, not causality.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.scatterplot(data=df, x="visits", y="sales", hue="channel", stats=True, title="auto")
```

## Output

![Explore numeric association](../assets/charts/sns-scatterplot.png)

## Parameters

`sns.scatterplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.scatterplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `size` | `None` |
| `style` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `sizes` | `None` |
| `size_order` | `None` |
| `size_norm` | `None` |
| `markers` | `True` |
| `style_order` | `None` |
| `legend` | `'auto'` |
| `ax` | `None` |
| `kwargs` | `required` |
