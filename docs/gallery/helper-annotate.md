# Add semantic marks to an existing line

Explicitly state chart kind when native artist inference would be ambiguous.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
import matplotlib.pyplot as native
fig,ax=native.subplots()
ax.plot(one.date,one.sales)
result=annotate(ax,kind="line",max_labels=6,highlight_mode="detail",horizontal=False)
```

## Output

![Add semantic marks to an existing line](../assets/charts/helper-annotate.png)
