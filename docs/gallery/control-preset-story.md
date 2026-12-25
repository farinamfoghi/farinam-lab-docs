# Story preset

Story uses a subtle grid and compact focus-first mark defaults.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
use(preset="story")
result = sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None,focus="Online")
```

## Output

![Story preset](../assets/charts/control-preset-story.png)
