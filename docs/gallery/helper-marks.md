# Inspect selected mark states

Coordinates are plotted positions, never assumed source IDs.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
ax=sns.lineplot(data=one,x="date",y="sales",errorbar=None)
ax.figure.canvas.draw()
result=get_marks(ax).head(6)
```

## Output

```text
layer  x_plot  y_plot                  label                       reason  priority   state  marker_visible
 line 20727.0  87.396            Max: 87.396                    Max / End         0 visible            True
 line 20454.0  33.000                Min: 33                  Min / Start         0 visible            True
 line 20574.0  61.000 Largest rise: +15 → 61                 Largest rise         1 visible            True
 line 20544.0  46.000  Largest fall: -3 → 46 Largest fall / Turning point         1 visible            True
```
