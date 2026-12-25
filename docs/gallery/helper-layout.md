# Change the bounded layout policy

All sizing controls are bounded; reset_layout_policy restores defaults.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
configure_layout(min_width=6,max_width=10,min_height=4,max_height=8,
    base_height=4.8,category_space=.55,label_space=.07,tick_char_inches=.08,dense_tick_angle=35,
    legend_space=.2,facet_gap=.4,plotly_pixels_per_inch=95,box_width=.6,grouped_box_width=.75,max_inline_vector_points=5000)
result=sns.barplot(data=df,x="region",y="sales",errorbar=None)
```

## Output

![Change the bounded layout policy](../assets/charts/helper-layout.png)
