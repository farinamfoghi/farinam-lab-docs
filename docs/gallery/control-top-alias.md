# Use the top_n spelling

> Legacy wrapper example: retains Other aggregation where applicable. Use [native ranking in 0.7.0](../guides/analysis-workflows.md) for `.fl.setup(top=...)` / `.fl.setup(bottom=...)` without Other.


top_n is a compatibility alias; never pass it together with top.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.countplot(data=df,x="region",top_n=3,sort="desc",highlights=True)
```

## Output

![Use the top_n spelling](../assets/charts/control-top-alias.png)
