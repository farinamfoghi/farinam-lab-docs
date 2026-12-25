# EDA preset

EDA raises the default mark budget and prefers detail.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
use(preset="eda")
result = sns.lineplot(data=one,x="date",y="sales",errorbar=None)
```

## Output

![EDA preset](../assets/charts/control-preset-eda.png)
