# Interactive time series

Trace values and native hover.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.line(monthly,x="date",y="sales",color="channel",markers=True)
```

## Output

[Open interactive output](../assets/charts/px-line.html)

![Rendered chart](../assets/charts/px-line.png)

## Parameters

`px.line` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.line.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `line_group` | `None` |
| `color` | `None` |
| `line_dash` | `None` |
| `symbol` | `None` |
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
| `line_dash_sequence` | `None` |
| `line_dash_map` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `markers` | `False` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `line_shape` | `None` |
| `render_mode` | `'auto'` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
