# Highlight the plotted distribution variable

Currency belongs to the data axis and bin range, not bin count.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.histplot(data=df,x="price",bins=12,unit="$",ref="median",title="auto")
```

## Output

![Highlight the plotted distribution variable](../assets/charts/control-density.png)
