# Farinam Lab 0.6.0 — correlation and outlier review

## Correlation heatmaps
Import Farinam Lab before plotting. Call ordinary Seaborn and then enhance its returned axes.

```python
import farinam_lab as fl
import seaborn as sns
ax = sns.heatmap(df.corr(method="spearman", numeric_only=True))
ax.fl.setup(mask_upper=True)
# Or:
ax = fl.corr(df, method="spearman", triangle="lower")
```

- Automatic correlation recognition requires a matching, unique row/column index, a symmetric matrix, finite coefficients within [-1, 1], and unit nonmissing diagonal. Constant-column NaNs are preserved. A symmetric unit-diagonal ordinary matrix may look identical to a correlation matrix; use `correlation=False` to opt out or `correlation=True` to force the mode.
- `mask_upper=True`, `mask_lower=True`, and `hide_diagonal=True` compose with the original mask. Native Seaborn cell labels are hidden only inside masked cells. Repeated setup and reset restore the original chart.
- Default correlation palette is RdBu_r, limits -1 and 1, two decimal labels and adaptive contrast. Explicit Seaborn arguments (including annot=False and custom annotation arrays) remain respected. Very dense matrices may omit generated labels rather than overlap.
- Seaborn calls made after importing the package are observed to retain exact annotation ownership and explicit options. Charts created before import only have rendered geometry; use explicit correlation mode; ambiguous text cannot reliably be distinguished from cell labels.

## Boxplots and outlier registry

```python
ax = sns.boxplot(data=df, x="Location", y="Temperature", whis=1.5)
ax.fl.setup(data=df, x="Location", y="Temperature",
           id_col="ID", dataset_id="weather")
ax.fl.outliers()  # real DataFrame, original row positions and source values
ax.fl.add_outliers()
fl.outliers()  # one observation per row, decreasing Outlier_Count
fl.outliers(min_count=2)
fl.outliers(view="details")
fl.outliers(view="history")
fl.outliers(summary=True)
fl.outliers(export="outliers.csv")
```

Details retain one latest detection per dataset, observation and variable; history retains distinct changes to thresholds/values. Source columns are prefixed with `source:` in details to avoid collisions. Consolidated rows restore original source-column names where safe. Review decisions are row-level:

```python
row = fl.outliers().iloc[0]
fl.review_outlier(row.dataset_id, row.row_key, status="Valid Extreme", notes="Reviewed")
```

Supported statuses: Pending, Valid Extreme, Suspected Error, Corrected, Excluded, Retained. No data are changed, deleted or winsorized by the registry. A record remains flagged until explicitly cleared; a later chart with fewer outliers does not erase historical flags. A row is keyed by unique explicit ID, unique index, or original row position plus duplicate index. After an explicit dataset_id and valid unique ID column are assigned, subsequent charts of the same DataFrame inherit these settings. Existing session records migrate only if their identities and reviews can be preserved without conflict. Use a consistent user-defined dataset_id and its stable ID column when reloading data after a kernel restart. A default session dataset ID isolates different DataFrame objects, including identical copies; it cannot safely identify a reloaded dataset after restart. Positional identities require unchanged ordering.

Use `ax.fl.setup(..., outlier_actions=True)` for optional ipywidgets actions; Python commands work without widgets, including `ax.fl.add_outliers(rows=[0, 2])`. Widget support depends on the notebook frontend and installed ipywidgets; no network calls are made. Named DataFrame, linear metric axis and verified box geometry are required for row identities; wide-form/anonymous arrays, transformed scale or custom group formatters may only provide geometry without source IDs. Native whis scalar or percentile pair and hue/order are captured at plotting time.

Registry is in-memory by default. Explicit opt-in local JSON persistence:
```python
fl.configure_outliers("my_registry.json")
# call again in a new kernel to load
fl.configure_outliers(None)  # disable persistence
```
JSON is intended for ordinary scalar tabular values; non-JSON object types serialize as text. It is not a substitute for the original dataset, typed archival format, or concurrent multi-process database. Explicit `fl.clear_outliers()` clears the registry (not the source). Do not use the same dataset_id for unrelated data.

Current executable notebook (updated for the 0.7.0 direct commands; historical 0.6.0 calls above remain valid): [correlation-outliers.ipynb](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/correlation-outliers.ipynb).

## Rendered examples and frontend compatibility

![Spearman correlation, light theme](images/correlation-outliers/spearman-light.png)

![Kendall correlation, dark theme](images/correlation-outliers/kendall-dark.png)

![Grouped source-aware boxplot](images/correlation-outliers/grouped-temperature.png)

The optional interactive controls were tested in JupyterLab 4.6.4 and Notebook 7.7.0. Install `ipywidgets` in the kernel and `jupyterlab_widgets` in the server environment when these are separate. A missing frontend widget renderer may display plain text instead of buttons; the Python API works independently. VS Code's widget webview depends on its Jupyter extension; actual clicking has not yet been verified in VS Code. Wide tables can require horizontal scrolling.
