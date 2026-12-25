# Cluster a numeric matrix

Clustering reorders the matrix; SciPy is required by Seaborn.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.clustermap(corr, cmap="vlag", center=0, figsize=(7,6))
```

## Output

![Cluster a numeric matrix](../assets/charts/sns-clustermap.png)

## Parameters

`sns.clustermap` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.clustermap.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `required` |
| `pivot_kws` | `None` |
| `method` | `'average'` |
| `metric` | `'euclidean'` |
| `z_score` | `None` |
| `standard_scale` | `None` |
| `figsize` | `(10, 10)` |
| `cbar_kws` | `None` |
| `row_cluster` | `True` |
| `col_cluster` | `True` |
| `row_linkage` | `None` |
| `col_linkage` | `None` |
| `row_colors` | `None` |
| `col_colors` | `None` |
| `mask` | `None` |
| `dendrogram_ratio` | `0.2` |
| `colors_ratio` | `0.03` |
| `cbar_pos` | `(0.02, 0.8, 0.05, 0.18)` |
| `tree_kws` | `None` |
| `kwargs` | `required` |
