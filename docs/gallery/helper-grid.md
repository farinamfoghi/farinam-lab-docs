# Build a composition with shared legend

Explicit figure dimensions override automatic sizing.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
fig,axes=make_grid(nrows=1,ncols=2,figsize=(10,4),sharey=True)
sns.barplot(data=df,x="region",y="sales",hue="channel",errorbar=None,ax=axes[0])
sns.pointplot(data=df,x="region",y="sales",hue="channel",errorbar=None,ax=axes[1])
share_legend(fig,loc="outside upper center",ncols=2)
result=fig
```

## Output

![Build a composition with shared legend](../assets/charts/helper-grid.png)
