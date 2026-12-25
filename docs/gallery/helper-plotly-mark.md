# Mark existing native Plotly traces

Manual annotations and underlying trace data stay intact.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
import plotly.express as native_px
fig=native_px.line(one,x="date",y="sales",markers=True)
result=mark_plotly(fig,max_labels=4,role="line",ecdfnorm="probability",highlight_mode="detail")
```

## Output

[Open interactive output](../assets/charts/helper-plotly-mark.html)

![Rendered chart](../assets/charts/helper-plotly-mark.png)
