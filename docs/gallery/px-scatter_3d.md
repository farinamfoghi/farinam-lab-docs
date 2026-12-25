# Interactive 3D relationship

Native 3D geometry; layout only, rotate in HTML.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.scatter_3d(df,x="visits",y="sales",z="margin",color="channel")
```

## Output

[Open interactive output](../assets/charts/px-scatter_3d.html)

![Rendered chart](../assets/charts/px-scatter_3d.png)

## Parameters

`px.scatter_3d` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.scatter_3d.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `z` | `None` |
| `color` | `None` |
| `symbol` | `None` |
| `size` | `None` |
| `text` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `error_x` | `None` |
| `error_x_minus` | `None` |
| `error_y` | `None` |
| `error_y_minus` | `None` |
| `error_z` | `None` |
| `error_z_minus` | `None` |
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `size_max` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `color_continuous_scale` | `None` |
| `range_color` | `None` |
| `color_continuous_midpoint` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `opacity` | `None` |
| `log_x` | `False` |
| `log_y` | `False` |
| `log_z` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `range_z` | `None` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
