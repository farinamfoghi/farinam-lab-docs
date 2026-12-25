# Retrieve all semantic candidates

The semantic report includes candidates omitted for space.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
ax=sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None)
ax.figure.canvas.draw()
result=get_chart_report(ax).head(8)
```

## Output

```text
layer series  x_plot  y_plot                  label                       reason      state
 line Online 20727.0  87.396            Max: 87.396                    Max / End    visible
 line Online 20454.0  33.000                Min: 33                  Min / Start    visible
 line Online 20574.0  61.000 Largest rise: +15 → 61                 Largest rise table only
 line Online 20544.0  46.000  Largest fall: -3 → 46 Largest fall / Turning point table only
 line Online 20513.0  49.000      Turning point: 49                Turning point table only
 line Retail 20727.0  87.200              Max: 87.2                    Max / End    visible
 line Retail 20454.0  38.000                Min: 38                  Min / Start table only
 line Retail 20605.0  68.000  Largest rise: +9 → 68                 Largest rise table only
```
