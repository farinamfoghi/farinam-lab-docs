# Rank and keep a lower-ranked focus

Top keeps the two strongest categories plus deliberately focused West. Other aggregates remaining source rows.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df, x="region", y="sales", estimator="sum",
    top=2, focus={"West":"red"}, sort=True, unit="$", errorbar=None, title="auto")
```

## Output

![Rank and keep a lower-ranked focus](../assets/charts/control-top-focus.png)
