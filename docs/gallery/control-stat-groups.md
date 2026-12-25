# Independent-group statistical overlay

Requires SciPy for group testing; the result assumes independent groups.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.violinplot(data=df,x="channel",y="sales",inner="quart",stats=True,cut=0)
```

## Output

![Independent-group statistical overlay](../assets/charts/control-stat-groups.png)
