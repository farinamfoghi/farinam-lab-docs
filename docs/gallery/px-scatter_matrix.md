# Interactive feature matrix

Native matrix; layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.scatter_matrix(df,dimensions=["visits","sales","margin"],color="channel")
```

## Output

[Open interactive output](../assets/charts/px-scatter_matrix.html)

![Rendered chart](../assets/charts/px-scatter_matrix.png)

## Parameters

`px.scatter_matrix` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.scatter_matrix.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `dimensions` | `None` |
| `color` | `None` |
| `symbol` | `None` |
| `size` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `color_continuous_scale` | `None` |
| `range_color` | `None` |
| `color_continuous_midpoint` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `opacity` | `None` |
| `size_max` | `None` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
