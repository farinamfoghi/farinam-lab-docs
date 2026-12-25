# Choose dark notebook appearance

Explicit dark works regardless of frontend theme detection.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
use(theme="dark")
result = sns.lineplot(data=monthly,x="date",y="sales",hue="channel",direct_labels=True,errorbar=None)
```

## Output

![Choose dark notebook appearance](../assets/charts/control-dark.png)
