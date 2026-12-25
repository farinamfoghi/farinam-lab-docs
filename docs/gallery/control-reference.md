# Target, average and median

Reference statistics summarize displayed bar estimates, not all underlying orders.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",errorbar=None,ref={"Target":80,"Average":"mean","Median":"median"},unit="$")
```

## Output

![Target, average and median](../assets/charts/control-reference.png)
