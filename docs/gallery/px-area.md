# Interactive stacked area

Stacked geometry stays native.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.area(monthly,x="date",y="sales",color="channel")
```

## Output

[Open interactive output](../assets/charts/px-area.html)

![Rendered chart](../assets/charts/px-area.png)

## Parameters

`px.area` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.area.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `line_group` | `None` |
| `color` | `None` |
| `pattern_shape` | `None` |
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
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `pattern_shape_sequence` | `None` |
| `pattern_shape_map` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `markers` | `False` |
| `orientation` | `None` |
| `groupnorm` | `None` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `line_shape` | `None` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
