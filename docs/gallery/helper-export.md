# Export a paper-quality PNG

Temporary size/theme adjustments are restored; explicit dpi is authoritative.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
from tempfile import TemporaryDirectory
use(preset="paper")
ax=sns.barplot(data=df,x="region",y="sales",errorbar=None)
with TemporaryDirectory() as folder:
    file=save(ax.figure,Path(folder)/"result.png",preset="paper",theme="light",dpi=240)
    export_bytes=file.stat().st_size
result=ax
```

## Output

![Export a paper-quality PNG](../assets/charts/helper-export.png)
