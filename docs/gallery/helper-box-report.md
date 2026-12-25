# Calculate exact boxplot statistics independently

Independent linear-scale whisker statistics, including all finite observations.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
r=boxplot_report(df,value="sales",group="region",hue="channel",id_col="order_id",
    whis=1.5,order=regions,hue_order=["Online","Retail"])
result=r.summary.head()
```

## Output

```text
group    hue  observations  minimum  lower_whisker  ...  median       q3  upper_whisker  maximum  outlier_count
 East Online            12    37.06          37.06  ...  89.445 125.7975         220.00   220.00              0
North Online            12    33.10          33.10  ... 110.950 120.5725         137.35   137.35              0
South Online            12    54.22          54.22  ...  72.555 100.1475         140.06   140.06              0
 West Online            12    31.44          31.44  ...  93.485 108.0575         136.06   136.06              0
 East Retail            12    66.10          66.10  ...  99.920 136.5775         142.84   142.84              0
```
