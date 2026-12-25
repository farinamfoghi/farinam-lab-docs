# Inspect policy and calculate dimensions

content_size uses actual content counts; values are inches.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
policy=get_layout_policy()
result = {"policy":repr(policy),"suggested size":content_size("bar",x_categories=10,y_categories=0,
    x_label_chars=18,y_label_chars=8,series=2,rows=1,cols=1),"reset":repr(reset_layout_policy())}
```

## Output

```text
{'policy': 'LayoutPolicy(min_width=5.2, max_width=12.5, min_height=3.8, max_height=10.0, base_height=4.65, category_space=0.52, label_space=0.065, tick_char_inches=0.075, dense_tick_angle=45.0, legend_space=0.2, facet_gap=0.35, plotly_pixels_per_inch=92.0, box_width=0.56, grouped_box_width=0.72, max_inline_vector_points=8000)', 'suggested size': (7.9, 4.65), 'reset': 'LayoutPolicy(min_width=5.2, max_width=12.5, min_height=3.8, max_height=10.0, base_height=4.65, category_space=0.52, label_space=0.065, tick_char_inches=0.075, dense_tick_angle=45.0, legend_space=0.2, facet_gap=0.35, plotly_pixels_per_inch=92.0, box_width=0.56, grouped_box_width=0.72, max_inline_vector_points=8000)'}
```
