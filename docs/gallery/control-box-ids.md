# Show source-row IDs and counts

Outlier IDs name matching source records; the median callout still carries the count.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.boxplot(data=df[df.region.isin(["East","West"])],x="region",y="sales",id_col="order_id",show_n=False,focus="outliers")
```

## Output

![Show source-row IDs and counts](../assets/charts/control-box-ids.png)
