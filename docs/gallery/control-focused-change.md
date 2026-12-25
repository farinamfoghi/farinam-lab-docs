# Compare percentage change for focused series

Each selected series uses its own nonzero starting displayed value.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lineplot(data=monthly,x="date",y="sales",hue="channel",focus=["Online","Retail"],pct_change=True,errorbar=None)
```

## Output

![Compare percentage change for focused series](../assets/charts/control-focused-change.png)
