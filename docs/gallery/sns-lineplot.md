# Follow a metric through time

The right labels identify verified series; extrema refer to the displayed values.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lineplot(data=monthly, x="date", y="sales", hue="channel", errorbar=None, direct_labels=True, title="Sales by month")
```

## Output

![Follow a metric through time](../assets/charts/sns-lineplot.png)

## Parameters

`sns.lineplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.lineplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `hue` | `None` |
| `size` | `None` |
| `style` | `None` |
| `units` | `None` |
| `weights` | `None` |
| `palette` | `None` |
| `hue_order` | `None` |
| `hue_norm` | `None` |
| `sizes` | `None` |
| `size_order` | `None` |
| `size_norm` | `None` |
| `dashes` | `True` |
| `markers` | `None` |
| `style_order` | `None` |
| `estimator` | `'mean'` |
| `errorbar` | `('ci', 95)` |
| `n_boot` | `1000` |
| `seed` | `None` |
| `orient` | `'x'` |
| `sort` | `True` |
| `err_style` | `'band'` |
| `err_kws` | `None` |
| `legend` | `'auto'` |
| `ci` | `'deprecated'` |
| `ax` | `None` |
| `kwargs` | `required` |
