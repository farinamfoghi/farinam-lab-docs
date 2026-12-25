# Matplotlib violin

Native estimates and medians; adaptive layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.violinplot([df.loc[df.region==g,"sales"] for g in regions], showmedians=True)
```

## Output

![Matplotlib violin](../assets/charts/plt-violinplot.png)

## Parameters

`plt.violinplot` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.violinplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `dataset` | `required` |
| `positions` | `None` |
| `vert` | `None` |
| `orientation` | `'vertical'` |
| `widths` | `0.5` |
| `showmeans` | `False` |
| `showextrema` | `True` |
| `showmedians` | `False` |
| `quantiles` | `None` |
| `points` | `100` |
| `bw_method` | `None` |
| `side` | `'both'` |
| `data` | `None` |
