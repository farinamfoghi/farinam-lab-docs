# Create a presentation-ready table

A native pandas Styler is returned; the DataFrame is unchanged.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result=style_table(summary,caption="Regional sales",fmt={"sales":"{:,.0f}"},bar_cols=["sales"],hide_index=True)
```

## Output

[Open the rendered table](../assets/charts/helper-table.html)

```text
region   sales  visits
  East 2442.21    2501
 North 2123.78    2636
 South 1956.92    2668
  West 1976.57    2673
```
