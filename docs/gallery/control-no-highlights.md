# Retain only the native chart

No automatic semantic marks are added.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.scatterplot(data=df,x="visits",y="sales",highlights=False)
```

## Output

![Retain only the native chart](../assets/charts/control-no-highlights.png)
