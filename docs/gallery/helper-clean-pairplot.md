# Create a readable pair grid

Reusable native PairGrid convenience.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result=clean_pairplot(df,vars=["visits","sales","margin"],hue="channel",corner=True,height=2.2)
```

## Output

![Create a readable pair grid](../assets/charts/helper-clean-pairplot.png)
