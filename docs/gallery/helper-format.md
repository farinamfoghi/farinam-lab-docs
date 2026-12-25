# Format values without losing tiny nonzero data

Numeric formatting and Mark record examples; PALETTE is immutable color tuple.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result={"number":format_number(123456.789,fmt=",.2f"),"tiny":format_number(.000023),"compact":human_fmt(123456,pos=None),"palette":PALETTE,"record":repr(Mark(1,2,"Peak","Max"))}
```

## Output

```text
{'number': '123,456.79', 'tiny': '2.3e-05', 'compact': '123K', 'palette': ('#245B78', '#C45E26', '#258777', '#8057A3', '#9E7C24', '#B74555', '#64748B', '#26354A'), 'record': "Mark(x=1, y=2, label='Peak', reason='Max', priority=0, offset_source=None, display_label=None, series=None, color=None, side=None)"}
```
