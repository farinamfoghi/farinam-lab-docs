# Rank and keep a lower-ranked focus

> Legacy wrapper example: retains Other aggregation where applicable. Use [native ranking in 0.7.0](../guides/analysis-workflows.md) for `.fl.setup(top=...)` / `.fl.setup(bottom=...)` without Other.


Top keeps the two strongest categories plus deliberately focused West. Other aggregates remaining source rows.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df, x="region", y="sales", estimator="sum",
    top=2, focus={"West":"red"}, sort=True, unit="$", errorbar=None, title="auto")
```

## Output

![Rank and keep a lower-ranked focus](../assets/charts/control-top-focus.png)
