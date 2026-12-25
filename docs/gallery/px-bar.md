# Interactive category comparison

Actual rendered bars; native hover remains available.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.bar(summary,x="region",y="sales",color="region",title="Total sales")
```

## Output

[Open interactive output](../assets/charts/px-bar.html)

![Rendered chart](../assets/charts/px-bar.png)

## Parameters

`px.bar` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.bar.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `color` | `None` |
| `pattern_shape` | `None` |
| `facet_row` | `None` |
| `facet_col` | `None` |
| `facet_col_wrap` | `0` |
| `facet_row_spacing` | `None` |
| `facet_col_spacing` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `text` | `None` |
| `base` | `None` |
| `error_x` | `None` |
| `error_x_minus` | `None` |
| `error_y` | `None` |
| `error_y_minus` | `None` |
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `color_continuous_scale` | `None` |
| `pattern_shape_sequence` | `None` |
| `pattern_shape_map` | `None` |
| `range_color` | `None` |
| `color_continuous_midpoint` | `None` |
| `opacity` | `None` |
| `orientation` | `None` |
| `barmode` | `'relative'` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `text_auto` | `False` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
