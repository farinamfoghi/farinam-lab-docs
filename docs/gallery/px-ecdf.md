# Interactive cumulative distribution

Label actual cumulative steps, not time growth.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.ecdf(df,x="sales",color="channel",ecdfnorm="probability")
```

## Output

[Open interactive output](../assets/charts/px-ecdf.html)

![Rendered chart](../assets/charts/px-ecdf.png)

## Parameters

`px.ecdf` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.ecdf.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `color` | `None` |
| `text` | `None` |
| `line_dash` | `None` |
| `symbol` | `None` |
| `facet_row` | `None` |
| `facet_col` | `None` |
| `facet_col_wrap` | `0` |
| `facet_row_spacing` | `None` |
| `facet_col_spacing` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `markers` | `False` |
| `lines` | `True` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `line_dash_sequence` | `None` |
| `line_dash_map` | `None` |
| `symbol_sequence` | `None` |
| `symbol_map` | `None` |
| `marginal` | `None` |
| `opacity` | `None` |
| `orientation` | `None` |
| `ecdfnorm` | `'probability'` |
| `ecdfmode` | `'standard'` |
| `render_mode` | `'auto'` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
