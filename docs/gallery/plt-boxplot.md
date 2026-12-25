# Matplotlib box

Native boxplot; use Seaborn named data or boxplot_report for verified IDs.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.boxplot([df.loc[df.region==g,"sales"] for g in regions], tick_labels=regions)
```

## Output

![Matplotlib box](../assets/charts/plt-boxplot.png)

## Parameters

`plt.boxplot` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.boxplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `x` | `required` |
| `notch` | `None` |
| `sym` | `None` |
| `vert` | `None` |
| `orientation` | `'vertical'` |
| `whis` | `None` |
| `positions` | `None` |
| `widths` | `None` |
| `patch_artist` | `None` |
| `bootstrap` | `None` |
| `usermedians` | `None` |
| `conf_intervals` | `None` |
| `meanline` | `None` |
| `showmeans` | `None` |
| `showcaps` | `None` |
| `showbox` | `None` |
| `showfliers` | `None` |
| `boxprops` | `None` |
| `tick_labels` | `None` |
| `flierprops` | `None` |
| `medianprops` | `None` |
| `meanprops` | `None` |
| `capprops` | `None` |
| `whiskerprops` | `None` |
| `manage_ticks` | `True` |
| `autorange` | `False` |
| `zorder` | `None` |
| `capwidths` | `None` |
| `label` | `None` |
| `data` | `None` |
