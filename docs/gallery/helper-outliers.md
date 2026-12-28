# Find IQR candidates by group

> Native 0.7.0: `ax = sns.boxplot(data=df, y="revenue")`, then `ax.fl.setup(outliers="add")` adds verified rows silently; `fl.outliers()` returns a consolidated registry. [Review workflow](../guides/analysis-workflows.md). The older independent IQR helper calculates candidates only; it does not register them.


Outliers are candidates for review, not instructions to delete rows.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result=flag_outliers(df,col="sales",group_col="region",id_col="order_id",whis=1.5,min_group_size=4).head(8)
```

## Output

```text
  id group  value  lower_fence  upper_fence side
O000  East  220.0       -13.96       216.26 high
```
