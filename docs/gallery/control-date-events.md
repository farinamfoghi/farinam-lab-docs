# Date event and campaign interval

Dates are short and adjacent event labels are placed on separate lanes.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
result = sns.lineplot(data=monthly,x="date",y="sales",hue="channel",
    ref={"Launch":"2026-04-01","Event":"2026-04-02","Campaign":("2026-04-01","2026-05-01")},
    direct_labels=True,errorbar=None,title="Launch and campaign")
```

## Output

![Date event and campaign interval](../assets/charts/control-date-events.png)
