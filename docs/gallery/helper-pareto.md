# Prioritize contribution

Bars show sums and the curve shows cumulative share of nonnegative contributions.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = pareto(data=df,x="region",y="sales",top=3,focus="East",unit="$",title="auto")
```

## Output

![Prioritize contribution](../assets/charts/helper-pareto.png)
