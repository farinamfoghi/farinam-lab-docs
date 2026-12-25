# Session defaults and temporary style

Session-wide options can be overridden on a chart; the context restores prior settings.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
use(theme="light",preset="clean",title="auto",unit="$",source="Synthetic",dpi=120,pandas_options=False,direct_labels="auto",dual_svg=False)
with style(theme="dark",preset="story"):
    result = sns.barplot(data=df,x="region",y="sales",errorbar=None)
```

## Output

![Session defaults and temporary style](../assets/charts/control-session.png)
