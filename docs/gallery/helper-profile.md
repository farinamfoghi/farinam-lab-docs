# Profile column quality

One row per physical column with missingness, dtype and finite summaries.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result=profile_data(df).head(8)
```

## Output

```text
 position   column   dtype  rows  nonmissing  ...         q1   median         mean         q3       max
        0 order_id  object    96          96  ...        NaN      NaN          NaN        NaN       NaN
        1   region  object    96          96  ...        NaN      NaN          NaN        NaN       NaN
        2  channel  object    96          96  ...        NaN      NaN          NaN        NaN       NaN
        3  segment  object    96          96  ...        NaN      NaN          NaN        NaN       NaN
        4   visits   int64    96          96  ...    78.7500   107.00   109.145833   145.2500    176.00
        5    price float64    96          96  ... 54514.9900 58768.39 59820.597396 64415.1250 110000.00
        6    sales float64    96          96  ...    62.8850    88.76    88.536250   113.0225    220.00
        7   margin float64    96          96  ...    15.3575    21.51    21.811979    27.9050     39.22
```
