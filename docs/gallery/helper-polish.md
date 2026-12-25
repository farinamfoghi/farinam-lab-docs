# Enhance an existing native Matplotlib chart

Native polishing reads existing artist geometry. Source shaping needs original data.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
import matplotlib.pyplot as native
fig,ax=native.subplots()
ax.bar(summary.region,summary.sales)
result = polish(ax,kind="bar",focus="West",ref="mean",unit="$",title="auto")
```

## Output

![Enhance an existing native Matplotlib chart](../assets/charts/helper-polish.png)
