# Paper preset

Paper uses compact typography and a high default export DPI.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
use(preset="paper")
result = sns.barplot(data=df,x="region",y="sales",errorbar=None)
```

## Output

![Paper preset](../assets/charts/control-preset-paper.png)
