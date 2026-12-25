# Style native axes and label bars

These helpers label the actual native artist values without mutating data.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
import matplotlib.pyplot as native
fig,ax=native.subplots()
ax.bar(summary.region,summary.sales)
label_bars(ax,fmt=",.0f",pct=False,hide_zero=True,label_type="edge",fontsize=9,padding=3,max_labels=8,highlight=True)
style_ax(ax,title="Revenue by region",subtitle="Total sales",xlabel="Region",ylabel="Revenue",source="Synthetic orders",compact_y=True,rotate_x=15)
add_refline(ax,value=summary.sales.mean(),axis="y",label="Average",color="#258777",ls="--",lw=1,show_value=True)
result=ax
```

## Output

![Style native axes and label bars](../assets/charts/helper-styling.png)
