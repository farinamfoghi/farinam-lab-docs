# Select the bottom categories

Negative top selects the lowest categories, plus explicit focus.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",top=-2,focus=["East","West"],errorbar=None)
```

## Output

![Select the bottom categories](../assets/charts/control-bottom.png)
