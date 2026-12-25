# Interactive share

Native percent labels.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.pie(summary,names="region",values="sales",hole=.35)
```

## Output

[Open interactive output](../assets/charts/px-pie.html)

![Rendered chart](../assets/charts/px-pie.png)

## Parameters

`px.pie` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.pie.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data_frame` | `None` |
| `names` | `None` |
| `values` | `None` |
| `color` | `None` |
| `facet_row` | `None` |
| `facet_col` | `None` |
| `facet_col_wrap` | `0` |
| `facet_row_spacing` | `None` |
| `facet_col_spacing` | `None` |
| `color_discrete_sequence` | `None` |
| `color_discrete_map` | `None` |
| `hover_name` | `None` |
| `hover_data` | `None` |
| `custom_data` | `None` |
| `category_orders` | `None` |
| `labels` | `None` |
| `title` | `None` |
| `subtitle` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
| `opacity` | `None` |
| `hole` | `None` |
