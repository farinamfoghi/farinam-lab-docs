# Automatic feature selection

A pair of numeric columns becomes a scatterplot.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = show(data=df,x="visits",y="sales",hue="channel",stats=True,title="auto")
```

## Output

![Automatic feature selection](../assets/charts/helper-show.png)
