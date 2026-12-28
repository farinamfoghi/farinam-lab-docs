# Select the bottom categories

> Legacy wrapper example: retains Other aggregation where applicable. Use [native ranking in 0.7.0](../guides/analysis-workflows.md) for `.fl.setup(top=...)` / `.fl.setup(bottom=...)` without Other.


Negative top selects the lowest categories, plus explicit focus.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",top=-2,focus=["East","West"],errorbar=None)
```

## Output

![Select the bottom categories](../assets/charts/control-bottom.png)
