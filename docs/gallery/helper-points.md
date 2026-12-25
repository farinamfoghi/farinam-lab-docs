# Select actual important observations

Result is a list of Point records with plotted coordinates and reasons.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result=important_points([1,2,3,4,5],[1,4,2,5,3],kind="line",max_points=5)
```

## Output

```text
[Point(index=3, x=4, y=5, reason='Max / Turning point', priority=0), Point(index=0, x=1, y=1, reason='Min / Start', priority=0), Point(index=1, x=2, y=4, reason='Largest rise / Turning point', priority=1), Point(index=2, x=3, y=2, reason='Largest fall / Turning point', priority=1), Point(index=4, x=5, y=3, reason='End', priority=2)]
```
