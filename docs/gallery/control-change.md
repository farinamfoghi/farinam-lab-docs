# Single-series start-to-end change

Percentage change is (end−start)/abs(start); detail shows more turning points.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lineplot(data=one,x="date",y="sales",pct_change=True,highlight_mode="detail",errorbar=None)
```

## Output

![Single-series start-to-end change](../assets/charts/control-change.png)
