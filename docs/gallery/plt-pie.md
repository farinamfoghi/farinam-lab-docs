# Matplotlib pie

Native percentage labels, adaptive layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.pie(summary.sales, labels=summary.region, autopct="%1.0f%%", startangle=90)
```

## Output

![Matplotlib pie](../assets/charts/plt-pie.png)

## Parameters

`plt.pie` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.pie.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `explode` | `None` |
| `labels` | `None` |
| `colors` | `None` |
| `autopct` | `None` |
| `pctdistance` | `0.6` |
| `shadow` | `False` |
| `labeldistance` | `1.1` |
| `startangle` | `0` |
| `radius` | `1` |
| `counterclock` | `True` |
| `wedgeprops` | `None` |
| `textprops` | `None` |
| `center` | `(0, 0)` |
| `frame` | `False` |
| `rotatelabels` | `False` |
| `normalize` | `True` |
| `hatch` | `None` |
| `data` | `None` |
