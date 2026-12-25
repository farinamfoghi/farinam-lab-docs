# Build named-feature panels

One list of named columns creates a grid. Panel headings stay short.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x=["region","channel","segment"],y="sales",title="auto",errorbar=None)
```

## Output

![Build named-feature panels](../assets/charts/control-panels.png)
