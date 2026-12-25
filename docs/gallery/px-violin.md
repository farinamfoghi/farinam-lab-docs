# Interactive violin

Native browser-computed density.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.violin(df,x="region",y="sales",box=True,points="outliers")
```

## Output

[Open interactive output](../assets/charts/px-violin.html)

![Rendered chart](../assets/charts/px-violin.png)

## Parameters

`px.violin` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.violin.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `x` | `None` |
| `y` | `None` |
| `color` | `None` |
| `facet_row` | `None` |
| `facet_col` | `None` |
| `facet_col_wrap` | `0` |
| `facet_row_spacing` | `None` |
| `facet_col_spacing` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `animation_frame` | `None` |
| `animation_group` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `orientation` | `None` |
| `violinmode` | `None` |
| `log_x` | `False` |
| `log_y` | `False` |
| `range_x` | `None` |
| `range_y` | `None` |
| `points` | `None` |
| `box` | `False` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
