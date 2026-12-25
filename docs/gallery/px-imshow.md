# Interactive matrix

Native matrix plus text when supported.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = px.imshow(corr,color_continuous_scale="RdBu",zmin=-1,zmax=1,text_auto=".2f")
```

## Output

[Open interactive output](../assets/charts/px-imshow.html)

![Rendered chart](../assets/charts/px-imshow.png)

## Parameters

`px.imshow` retains the upstream signature. See the [native parameter reference](https://plotly.com/python-api-reference/generated/plotly.express.imshow.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `img` | `required` |
| `zmin` | `None` |
| `zmax` | `None` |
| `origin` | `None` |
| `labels` | `{}` |
| `x` | `None` |
| `y` | `None` |
| `animation_frame` | `None` |
| `facet_col` | `None` |
| `facet_row` | `None` |
| `facet_col_wrap` | `None` |
| `facet_col_spacing` | `None` |
| `facet_row_spacing` | `None` |
| `color_continuous_scale` | `None` |
| `color_continuous_midpoint` | `None` |
| `range_color` | `None` |
| `title` | `None` |
| `template` | `None` |
| `width` | `None` |
| `height` | `None` |
| `aspect` | `None` |
| `contrast_rescaling` | `None` |
| `binary_string` | `None` |
| `binary_backend` | `'auto'` |
| `binary_compression_level` | `4` |
| `binary_format` | `'png'` |
| `text_auto` | `False` |
