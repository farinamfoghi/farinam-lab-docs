# Limit automatic labels

The mark budget is a ceiling, not a promise that every mark fits.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lineplot(data=one,x="date",y="sales",max_labels=2,highlight_mode="detail",errorbar=None)
```

## Output

![Limit automatic labels](../assets/charts/control-budget.png)
