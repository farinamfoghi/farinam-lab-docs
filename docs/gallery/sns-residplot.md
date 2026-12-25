# Inspect regression residuals

Residuals around zero help diagnose a simple model fit.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.residplot(data=df, x="visits", y="sales", lowess=True, scatter_kws={"s":30})
```

## Output

![Inspect regression residuals](../assets/charts/sns-residplot.png)

## Parameters

`sns.residplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.residplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `x_partial` | `None` |
| `y_partial` | `None` |
| `lowess` | `False` |
| `order` | `1` |
| `robust` | `False` |
| `dropna` | `True` |
| `label` | `None` |
| `color` | `None` |
| `scatter_kws` | `None` |
| `line_kws` | `None` |
| `ax` | `None` |
