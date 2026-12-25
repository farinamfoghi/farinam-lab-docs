# Show share of displayed totals

Share uses actual displayed nonnegative bar estimates, not hidden rows.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",estimator="sum",pct=True,errorbar=None)
```

## Output

![Show share of displayed totals](../assets/charts/control-pct.png)
