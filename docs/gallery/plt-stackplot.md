# Matplotlib stacked area

Stacked shape remains native; no unverified extrema.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.stackplot(one.date, one.sales, monthly.loc[monthly.channel=="Retail","sales"], labels=["Online","Retail"])
```

## Output

![Matplotlib stacked area](../assets/charts/plt-stackplot.png)

## Parameters

`plt.stackplot` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.stackplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `args` | `required` |
| `labels` | `()` |
| `colors` | `None` |
| `hatch` | `None` |
| `baseline` | `'zero'` |
| `data` | `None` |
| `kwargs` | `required` |
