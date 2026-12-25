# Compare two rendered group estimates

Delta compares the two displayed hue estimates per category.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",hue="channel",diff=True,errorbar=None)
```

## Output

![Compare two rendered group estimates](../assets/charts/control-diff.png)
