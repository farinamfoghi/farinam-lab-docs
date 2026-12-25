# Fit a simple relationship

The native regression fit and correlation are descriptive; no causal claim.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.regplot(data=df, x="visits", y="sales", ci=None, scatter_kws={"s":35}, stats=True, title="auto")
```

## Output

![Fit a simple relationship](../assets/charts/sns-regplot.png)

## Parameters

`sns.regplot` retains the upstream signature. See the [native parameter reference](https://seaborn.pydata.org/generated/seaborn.regplot.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `data` | `None` |
| `x` | `None` |
| `y` | `None` |
| `x_estimator` | `None` |
| `x_bins` | `None` |
| `x_ci` | `'ci'` |
| `scatter` | `True` |
| `fit_reg` | `True` |
| `ci` | `95` |
| `n_boot` | `1000` |
| `units` | `None` |
| `seed` | `None` |
| `order` | `1` |
| `logistic` | `False` |
| `lowess` | `False` |
| `robust` | `False` |
| `logx` | `False` |
| `x_partial` | `None` |
| `y_partial` | `None` |
| `truncate` | `True` |
| `dropna` | `True` |
| `x_jitter` | `None` |
| `y_jitter` | `None` |
| `label` | `None` |
| `color` | `None` |
| `marker` | `'o'` |
| `scatter_kws` | `None` |
| `line_kws` | `None` |
| `ax` | `None` |
