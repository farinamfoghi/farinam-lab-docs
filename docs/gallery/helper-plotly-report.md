# Read Plotly semantic candidates

Returns trace candidates, not inferred input IDs.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
fig=px.line(one,x="date",y="sales")
result=get_plotly_report(fig).head(8)
```

## Output

```text
series     x_plot  y_plot                    label                       reason   state
 Trace 2026-10-01  87.396              Max: 87.396                    Max / End visible
 Trace 2026-01-01  33.000                  Min: 33                  Min / Start visible
 Trace 2026-05-01  61.000 Largest rise: 61 (Δ +15)                 Largest rise visible
 Trace 2026-04-01  46.000  Largest fall: 46 (Δ -3) Largest fall / Turning point visible
 Trace 2026-03-01  49.000        Turning point: 49                Turning point visible
```
