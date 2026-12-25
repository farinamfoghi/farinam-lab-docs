# Compare before and after

One observed pair per distinct category; lines connect paired values.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = dumbbell(data=paired,y="region",left="before",right="after",sort=True,focus="West",unit="$",title="auto")
```

## Output

![Compare before and after](../assets/charts/helper-dumbbell.png)
