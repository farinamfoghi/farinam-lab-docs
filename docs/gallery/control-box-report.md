# Request the complete outlier table

show_report=True requests a notebook table; the full report remains accessible.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
ax = sns.boxplot(data=df,x="region",y="sales",id_col="order_id",show_report=True)
report = get_boxplot_report(ax)
result = report.outliers.head()
```

## Output

```text
group row_id  row_position  value side
 East   O000             0  220.0 high
```
