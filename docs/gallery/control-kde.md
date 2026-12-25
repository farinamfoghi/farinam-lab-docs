# Horizontal density reference

The horizontal reference line intersects the price axis.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.kdeplot(data=df,y="price",fill=True,unit="$",ref="mean")
```

## Output

![Horizontal density reference](../assets/charts/control-kde.png)
