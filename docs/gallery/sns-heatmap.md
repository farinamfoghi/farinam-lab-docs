# Read a correlation matrix

> For the current native heatmap workflow, import Farinam Lab first and use `sns.heatmap(matrix).fl.setup(mask_upper=True)` or `fl.corr(df, method="spearman", triangle="lower")`. See [executed correlation examples](../guides/analysis-workflows.md).


Cells show signed correlations; masking the redundant triangle aids reading.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.heatmap(corr, mask_upper=True, cmap="vlag", center=0, fmt=".2f", title="Numeric correlations")
```

## Output

![Read a correlation matrix](../assets/charts/sns-heatmap.png)

## Parameters

`sns.heatmap` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.heatmap.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `required` |
| `vmin` | `None` |
| `vmax` | `None` |
| `cmap` | `None` |
| `center` | `None` |
| `robust` | `False` |
| `annot` | `None` |
| `fmt` | `'.2g'` |
| `annot_kws` | `None` |
| `linewidths` | `0` |
| `linecolor` | `'white'` |
| `cbar` | `True` |
| `cbar_kws` | `None` |
| `cbar_ax` | `None` |
| `square` | `False` |
| `xticklabels` | `'auto'` |
| `yticklabels` | `'auto'` |
| `mask` | `None` |
| `ax` | `None` |
| `kwargs` | `required` |
