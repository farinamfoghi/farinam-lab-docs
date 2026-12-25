# Interactive distribution

Browser-computed bins stay native.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.histogram(df,x="price",color="channel",nbins=12,barmode="overlay",opacity=.7)
```

## Output

[Open interactive output](../assets/charts/px-histogram.html)

![Rendered chart](../assets/charts/px-histogram.png)

## Parameters

`px.histogram` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.histogram.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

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
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `pattern_shape_sequence` | `None` |
| `pattern_shape_map` | `None` |
| `marginal` | `None` |
| `opacity` | `None` |
| `orientation` | `None` |
| `barmode` | `'relative'` |
| `barnorm` | `None` |
| `histnorm` | `None` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `histfunc` | `None` |
| `cumulative` | `None` |
| `nbins` | `None` |
| `text_auto` | `False` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
