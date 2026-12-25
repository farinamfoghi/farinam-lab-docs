# Interactive binned heatmap

Browser-computed density; no invented bin totals.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.density_heatmap(df,x="visits",y="sales",nbinsx=12,nbinsy=12)
```

## Output

[Open interactive output](../assets/charts/px-density_heatmap.html)

![Rendered chart](../assets/charts/px-density_heatmap.png)

## Parameters

`px.density_heatmap` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.density_heatmap.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `z` | `None` |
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
| `orientation` | `None` |
| `color_continuous_scale` | `None` |
| `range_color` | `None` |
| `color_continuous_midpoint` | `None` |
| `marginal_x` | `None` |
| `marginal_y` | `None` |
| `opacity` | `None` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `histfunc` | `None` |
| `histnorm` | `None` |
| `nbinsx` | `None` |
| `nbinsy` | `None` |
| `text_auto` | `False` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
