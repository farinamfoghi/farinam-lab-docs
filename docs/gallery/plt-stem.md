# Matplotlib stem

Native line/stem geometry, layout only.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = plt.stem(range(len(one)), one.sales)
```

## Output

![Matplotlib stem](../assets/charts/plt-stem.png)

## Parameters

`plt.stem` retains the upstream signature. See the [native parameter reference](https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.stem.html) for types, accepted values, and native examples; see [Farinam controls](../reference/controls.md) for enhancements.

| Parameter | Default |
|---|---|
| `args` | `required` |
| `linefmt` | `None` |
| `markerfmt` | `None` |
| `basefmt` | `None` |
| `bottom` | `0` |
| `label` | `None` |
| `orientation` | `'vertical'` |
| `data` | `None` |
