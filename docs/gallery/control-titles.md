# Write explanatory titles and footnotes

Title, subtitle and source identify the number and provenance.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.barplot(data=df,x="region",y="sales",title="Average sales",subtitle="Mean sales per order",source="Synthetic example",errorbar=None)
```

## Output

![Write explanatory titles and footnotes](../assets/charts/control-titles.png)
