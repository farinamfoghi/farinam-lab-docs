# Explain variability and source outliers

> Native 0.7.0: `ax = sns.boxplot(data=df, y="revenue")`, then `ax.fl.setup(outliers="add")` adds verified rows silently; `fl.outliers()` returns a consolidated registry. [Review workflow](../guides/analysis-workflows.md). The older independent IQR helper calculates candidates only; it does not register them.


Median, quartiles and verified outliers explain the distribution. Candidates are not automatically errors.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.boxplot(data=df[df.region.isin(["East","West"])], x="region", y="sales", id_col="order_id", show_n=True, title="auto")
```

## Output

![Explain variability and source outliers](../assets/charts/sns-boxplot.png)

## Parameters

`sns.boxplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.boxplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `order` | `None` |
| `hue_order` | `None` |
| `orient` | `None` |
| `color` | `None` |
| `palette` | `None` |
| `saturation` | `0.75` |
| `fill` | `True` |
| `dodge` | `'auto'` |
| `width` | `0.8` |
| `gap` | `0` |
| `whis` | `1.5` |
| `linecolor` | `'auto'` |
| `linewidth` | `None` |
| `fliersize` | `None` |
| `hue_norm` | `None` |
| `native_scale` | `False` |
| `log_scale` | `None` |
| `formatter` | `None` |
| `legend` | `'auto'` |
| `ax` | `None` |
| `kwargs` | `required` |
