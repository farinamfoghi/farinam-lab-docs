# Compare several numeric measures

The y list creates separate panels, not a misleading dual axis.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y=["sales","margin"],title="auto",errorbar=None)
```

## Output

![Compare several numeric measures](../assets/charts/control-panels-y.png)
