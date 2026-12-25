# Matplotlib error bars

Uncertainty bars are not observations.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.errorbar(range(4), paired.after, yerr=[25,30,20,35], fmt="o-")
```

## Output

![Matplotlib error bars](../assets/charts/plt-errorbar.png)

## Parameters

`plt.errorbar` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.errorbar.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `y` | `required` |
| `yerr` | `None` |
| `xerr` | `None` |
| `fmt` | `''` |
| `ecolor` | `None` |
| `elinewidth` | `None` |
| `capsize` | `None` |
| `barsabove` | `False` |
| `lolims` | `False` |
| `uplims` | `False` |
| `xlolims` | `False` |
| `xuplims` | `False` |
| `errorevery` | `1` |
| `capthick` | `None` |
| `data` | `None` |
| `kwargs` | `required` |
