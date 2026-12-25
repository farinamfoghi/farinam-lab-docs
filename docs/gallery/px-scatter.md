# Interactive relationship

Actual points; source IDs in native hover, not guessed.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.scatter(df,x="visits",y="sales",color="channel",hover_name="order_id")
```

## Output

[Open interactive output](../assets/charts/px-scatter.html)

![Rendered chart](../assets/charts/px-scatter.png)

## Parameters

`px.scatter` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.scatter.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `color` | `None` |
| `symbol` | `None` |
| `size` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `text` | `None` |
| `facet_row` | `None` |
| `facet_col` | `None` |
| `facet_col_wrap` | `0` |
| `facet_row_spacing` | `None` |
| `facet_col_spacing` | `None` |
| `error_x` | `None` |
| `error_x_minus` | `None` |
| `error_y` | `None` |
| `error_y_minus` | `None` |
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `orientation` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `color_continuous_scale` | `None` |
| `range_color` | `None` |
| `color_continuous_midpoint` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `opacity` | `None` |
| `size_max` | `None` |
| `marginal_x` | `None` |
| `marginal_y` | `None` |
| `trendline` | `None` |
| `trendline_options` | `None` |
| `trendline_color_override` | `None` |
| `trendline_scope` | `'trace'` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `render_mode` | `'auto'` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
