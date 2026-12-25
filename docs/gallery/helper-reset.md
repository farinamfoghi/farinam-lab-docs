# Configure and restore the notebook session

Legacy setup is opt-in; reset restores process defaults.

## Example

Run the [shared data setup](../guides/data.md) once, then run this cell.

```python
setup_notebook(dpi=120,pandas_options=True,theme="light",dual_svg=False)
reset_notebook()
state=use(theme="light")
reset()
result={"configured theme":state.theme,"restored":True}
```

## Output

```text
{'configured theme': 'light', 'restored': True}
```
