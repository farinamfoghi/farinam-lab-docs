# API reference

Native accessor, grid, session and analysis functions. For chart-specific semantics see [Native accessor](reference/native-accessor.md); the complete generated [function reference](reference/functions.md) covers compatibility functions too. Examples below use the synthetic dataset from [Quickstart](QUICKSTART.md). Parameter fragments are illustrative, not intended to combine all options in a single call.

## Notebook setup

`fl.setup(*, palette, theme, preset, accent_bar, title, source, unit, sort, top, interactive, bar_color, horiz_line, vert_line, show_marker, legend, auto, profile, reset, **options)`

All arguments are optional. A settings-only cell sets notebook defaults. After plotting, use the same call in that cell for the current figure. See [grouped rankings and import compatibility](RELEASE_0.8.3.md). For Persian help, use `fl.hint("grid", lang="fa")`.

## ChartAccessor.setup

| Parameter | Default | Example | Contract |
|---|---|---|---|
| `kind` | `None` | `kind="bar"` | Override ambiguous inferred chart geometry. |
| `show_marker` | `'all'` | `show_marker=["max", "min"]` | Select callouts; all/none, names, lists, dictionaries or verified templates. |
| `marker_mode` | `'auto'` | `marker_mode="detail"` | Auto, focus or detailed marks. |
| `max_labels` | `None` | `max_labels=6` | Limit visible analytical annotations. |
| `box_stats` | `'all'` | `box_stats="median"` | All structural whisker/box statistics, median plus outliers, or False. |
| `x_marker` | `None` | `x_marker={"2026-06-01": "purple"}` | Highlight a verified plotted x coordinate, name or min/max. |
| `y_marker` | `None` | `y_marker={"max": "green"}` | Highlight a verified plotted y coordinate or min/max; deduplicates default marks. |
| `color` | `None` | `color={"West": "seagreen"}` | Recolor data artists; mapping highlights named categories or hue series. |
| `bar_color` | `None` | `bar_color={"Online": "green"}` | Bar-specific color or highlighted category/hue mapping. |
| `line_color` | `None` | `line_color={"Online": "green"}` | Line-specific color or highlighted series mapping. |
| `point_color` | `None` | `point_color="teal"` | Scatter/point-specific color. |
| `box_color` | `None` | `box_color="teal"` | Box-specific color. |
| `palette` | `None` | `palette="viridis"` | Named palette or list of colors. |
| `alpha` | `None` | `alpha=0.7` | Artist opacity. |
| `horiz_line` | `None` | `horiz_line={"Target": 60000}` | Horizontal reference line or span; mean/median for horizontal distribution. |
| `vert_line` | `None` | `vert_line={"Launch": "2026-06-01"}` | Vertical reference line, event date or span; mean/median for vertical distribution. |
| `note` | `None` | `note="Synthetic data"` | Small corner annotation or named coordinate note. |
| `size` | `'auto'` | `size=(9, 5)` | Adaptive size, None to preserve, named size or inches tuple. |
| `x_lim` | `None` | `x_lim=(0, 100000)` | Explicit horizontal bounds or zero origin. |
| `y_lim` | `None` | `y_lim="zero"` | Explicit vertical bounds or zero origin. |
| `x_scale` | `None` | `x_scale="log"` | Linear, logarithmic, or symlog (native only). |
| `y_scale` | `None` | `y_scale="log"` | Linear, logarithmic, or symlog (native only). |
| `invert_x` | `None` | `invert_x=True` | Reverse horizontal axis. |
| `invert_y` | `None` | `invert_y=True` | Reverse vertical axis. |
| `unit` | `None` | `unit="$"` | Primary metric unit; histogram and KDE use the data axis. |
| `x_unit` | `None` | `x_unit="kg"` | Explicit horizontal data unit. |
| `y_unit` | `None` | `y_unit="$"` | Explicit vertical data unit. |
| `compact` | `'auto'` | `compact=True` | Enable abbreviated numeric formatting; auto or False also supported. |
| `decimals` | `None` | `decimals=1` | Explicit decimal precision. |
| `rotate_x` | `'auto'` | `rotate_x=45` | Horizontal tick rotation in degrees or auto. |
| `title` | `None` | `title="auto"` | Explicit title or chart-aware auto title. |
| `subtitle` | `None` | `subtitle="Mean order value"` | Text or True for automatic subtitle when supported. |
| `source` | `None` | `source="Synthetic data"` | Source footer. |
| `x_label` | `None` | `x_label="Region"` | Replace horizontal axis label. |
| `y_label` | `None` | `y_label="Revenue"` | Replace vertical axis label. |
| `theme` | `None` | `theme="dark"` | Auto/light/dark appearance. |
| `preset` | `None` | `preset="paper"` | Clean/story/eda/paper styling. |
| `legend` | `'auto'` | `legend="direct"` | Auto/direct/top/outside/shared/True/False; direct for eligible lines, shared on figure/grid. |
| `spines` | `'clean'` | `spines="clean"` | Clean/all/none axis borders. |
| `grid` | `'y'` | `grid="both"` | Grid orientation x/y/both or False. |
| `font_size` | `None` | `font_size=10` | Local font size in points. |
| `rtl` | `'auto'` | `rtl=True` | Enable Persian/Arabic shaping; auto supported with optional extras. |
| `stats` | `False` | `stats=True` | Correlation, regression, or supported source-aware group tests. |
| `pct` | `False` | `pct=True` | Rendered shares for compatible nonnegative values. |
| `pct_change` | `False` | `pct_change=True` | Start/end change for up to four lines, the leading eligible series or an explicit selection. |
| `diff` | `False` | `diff=True` | Difference between two displayed estimates. Incomplete pairs have no delta. |
| `sort` | `None` | `sort="desc"` | Sort selected bars by displayed value. Use asc, desc or True. |
| `mask_upper` | `False` | `mask_upper=True` | Mask upper triangle (cells and owned labels). |
| `mask_lower` | `False` | `mask_lower=True` | Mask lower triangle. |
| `hide_diagonal` | `False` | `hide_diagonal=True` | Mask diagonal too. |
| `correlation` | `"auto"` | `correlation=True` | Force or disable correlation defaults. |
| `dataset_id` | `None` | `dataset_id="orders"` | Stable dataset identity for registry. |
| `outlier_actions` | `False` | `outlier_actions=True` | Optional widget controls only. |
| `outliers` | `None` | `outliers="add"` | add/view/registry/summary; direct action without widgets. |
| `outlayers` | `None` | `outlayers="add to data frame"` | Accepted alias; prefer outliers. |
| `outlier_rows` | `None` | `outlier_rows=[0]` | Zero-based chart outlier table positions, only with add. |
| `top` | `None` | `top=5` | Highest N finite rendered bars. |
| `bottom` | `None` | `bottom=5` | Lowest N finite rendered bars. |
| `top_labels` | `None` | `top_labels=3` | Label highest N observations without filtering them. |
| `bottom_labels` | `None` | `bottom_labels=2` | Label lowest N observations. |
| `highlight` | `False` | `highlight=True` | Emphasize selected ranked labels. |
| `hue_include` | `None` | `hue_include=["Online","Store"]` | Include named hue groups. |
| `hue_exclude` | `None` | `hue_exclude=["Partner"]` | Exclude named hue groups. |
| `top_hue` | `None` | `top_hue=2` | Highest N hue groups. |
| `bottom_hue` | `None` | `bottom_hue=1` | Lowest N hue groups. |
| `hue_rank_by` | `None` | `hue_rank_by="sum"` | Source mean/sum/count/median; None only when estimator inference is safe. |
| `rank_scope` | `"auto"` | `rank_scope="global"` | Auto ranks grouped bars per category. Explicit scopes include global, within_hue and within_x. |
| `show_n` | `'auto'` | `show_n=True` | Display verified observation counts where supported. |
| `data` | `None` | `data=df` | Bind actual source data to the plotted geometry. |
| `id_col` | `None` | `id_col="id"` | Source row identifier, when matching source is provided. |
| `focus` | `None` | `focus="Online"` | Focus a name/list/mapping of verified categories or series. |
| `x` | `None` | `x="region"` | Source x column to clarify matching. |
| `y` | `None` | `y="revenue"` | Source y column to clarify matching. |
| `hue` | `None` | `hue="channel"` | Source hue column to clarify matching. |
| `whis` | `None` | `whis=1.5` | Actual boxplot whisker rule; must match native plot. |
| `font` | `None` | `font="DejaVu Sans"` | Preferred installed font; fallback if unavailable. |
| `interactive` | `False` | `interactive=True` | Convert supported Matplotlib geometry to a new Plotly figure; default False returns native object. |


### Executable examples

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import farinam_lab as fl

df = pd.DataFrame({"region": ["North", "North", "South", "South"],
                   "revenue": [54000, 64000, 43000, 56000]})
ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup(title="auto", color={"North": "green"}, unit="$",
            y_marker={"max": "green"}, horiz_line={"Target": 60000})
print(ax.fl.insights().to_markdown())
ax.fl.save("revenue.png", theme="light")
plt.show()
```

## Chart methods

| Method | Contract |
|---|---|
| `ax.fl.setup(**options)` | Enhance native object; returns same object except interactive=True. |
| `ax.fl.reset()` | Restore accessor-managed appearance and remove its owned artists. |
| `ax.fl.report()` | Mark report, verified BoxplotReport or per-panel report. |
| `ax.fl.outliers()` | Verified chart-level source-row detections as a DataFrame. |
| `ax.fl.add_outliers(rows=None)` | Register all or selected chart table positions and return consolidated registry. |
| `ax.fl.insights()` | Auto-draw when needed, then return structured evidence; use .to_markdown() or .to_dict(). |
| `ax.fl.save(path, preset=None, theme="current", dpi=None)` | Export, restoring display appearance afterward. |
| `ax.fl.to_plotly(close_mpl=False)` | Convert supported native geometry, retaining original unless opted out. |

## Grid and session

### `fl.at(row, col)`

Return the Matplotlib Axes at a one-based position in the current cell. Use `ax=fl.at(1, 2)` for the second column. A new notebook cell starts a fresh figure. In a script, call `plt.show()` to finish the layout. [Grid examples](RELEASE_0.8.2.md)

### `fl.grid`

`fl.grid(*args, rows=None, cols=None, row=None, col=None, share_x=False, share_y=False, size='auto')`

With no dimensions, `g = fl.grid()` grows whenever you request a new position, keeping the existing Axes. A size tuple sets the initial width and height of a panel in inches. To fix the shape, specify dimensions or a named mosaic. `fl.grid(2, 2)`, `fl.grid("AB / CC")`, `g(1, 2)`, `g("A")`. Rows/cols (or row/col) set shape; share_x/share_y share scales; size sets inches.

### `g.fl.setup`

`g.fl.setup(self, *, title=None, subtitle=None, source=None, legend='auto', theme=None, preset=None, size='auto', hide_empty=True, interactive=False, **panel_defaults)`

Parent-level title/subtitle/source/legend/theme/preset/size; hide_empty hides blank panels; interactive converts the grid; panel_defaults are the setup options above. Explicitly configured panels keep their settings.

### `fl.use`

`fl.use(*, theme: Literal['auto', 'light', 'dark'] = 'auto', preset: str = 'clean', title: str | bool | None = None, source: str | None = None, unit: str | None = None, direct_labels: str | bool = 'auto', dpi: float = 120, pandas_options: bool = True, dual_svg: bool = False, font: str | None = None) -> farinam_lab.session.Session`

Set session defaults: theme/preset/title/source/unit, direct_labels auto/True/False, dpi, reversible pandas_options, dual_svg opt-in, font override.

### `fl.style`

`fl.style(**changes: Any) -> Iterator[farinam_lab.session.Session]`

Context manager temporarily applying session options e.g. with fl.style(theme="dark").

### `fl.reset`

`fl.reset() -> None`

Restore prior settings.

### `fl.profile_data`

`fl.profile_data(df)`

Profile column dtypes, missingness and numeric summaries, without mutating df.

### `fl.flag_outliers`

`fl.flag_outliers(df, col, group_col=None, id_col=None, whis=1.5, *, min_group_size=4)`

IQR screening of col, optionally by group_col and with id_col, actual whis and minimum group size.

### `fl.style_table`

`fl.style_table(df, caption=None, fmt=None, bar_cols=None, hide_index=False)`

Pandas Styler; caption, numeric format mapping fmt, bar_cols and hide_index.

### `fl.dumbbell`

`fl.dumbbell(data: pandas.core.frame.DataFrame, y: str, left: str, right: str, *, sort: bool = True, focus=None, unit: str | None = None, title: str | bool = 'auto', source=None, theme=None, palette=None, interactive=None, ax=None)`

Compare one pair per category; y/left/right source columns, sort/focus/unit/title/ax.

### `fl.pareto`

`fl.pareto(data: pandas.core.frame.DataFrame, x: str, y: str | None = None, *, top: int = 10, focus=None, unit: str | None = None, title: str | bool = 'auto', source=None, theme=None, palette=None, interactive=None, ax=None)`

Rank count or sum by x; optional y metric, top, focus, unit, title and ax.

### `fl.show`

`fl.show(data: pandas.core.frame.DataFrame, x=None, y=None, hue=None, **options)`

Automatic chart choice for source data and x/y/hue columns, or feature lists; options depend on chart.

### `fl.insights`

`fl.insights(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure) -> farinam_lab.insight_report.InsightReport`

Structured report for a native axes or figure.

### `fl.save`

`fl.save(fig: matplotlib.figure.Figure, path: str | pathlib._local.Path, *, preset: str | None = None, theme: str = 'current', dpi: float | None = None) -> pathlib._local.Path`

Save figure to path; export preset, theme, dpi.

### `fl.configure_layout`

`fl.configure_layout(**changes)`

Override shared layout policy with keyword arguments; inspect with get_layout_policy and restore with reset_layout_policy.

## Compatibility and other functions

The full [function reference](reference/functions.md) documents additional helpers and legacy aliases. Existing notebook code can keep using them.

| Public function | Purpose / common parameters | Return |
|---|---|---|
| `setup_notebook(dpi=120, pandas_options=True, theme="auto")` | Set reversible plotting defaults | no value |
| `reset_notebook()` | Restore prior global settings and template | no value |
| `make_grid(nrows=1,ncols=1,figsize=None,**kwargs)` | Create Matplotlib subplots with constrained layout by default | Figure, Axes or axes array |
| `style_ax(ax,title=None,subtitle=None,xlabel=None,ylabel=None,source=None,compact_y=False,compact_x=False,rotate_x=None)` | Improve axis presentation; preserves plotted data | Axes |
| `label_bars(ax,fmt=None,pct=False,hide_zero=True,label_type="edge",...,max_labels=14,highlight=True)` | Actual rendered bar values, optional centered native labels; pct assumes values already in 0–100 units | Axes |
| `add_refline(ax,value,axis="y",label=None,...)` | Label a target/average line; supports date-axis values | Axes |
| `annotate(ax,kind="line",max_labels=12,fmt=None,stat=None,horizontal=False,hist_multiple=None,highlight_mode="auto")` | Explicitly label the known chart type on a native axes | Axes |
| `configure_layout(**changes)` / `reset_layout_policy()` | Shared bounded sizing variables; explicit figure sizes are preserved | LayoutPolicy |
| `content_size(kind,...)` / `get_layout_policy()` | Compute chart dimensions / inspect variables | tuple / LayoutPolicy |
| `get_boxplot_report(ax)` | Verified named-column axes-level boxplot summary and all original row IDs | BoxplotReport |
| `boxplot_report(data,value,group=None,...)` | Compute raw linear-scale whisker statistics and outliers, independent of plot | BoxplotReport |
| `get_chart_report(ax)` / `get_plotly_report(fig)` | All available semantic candidates, including those moved to tables | DataFrame |
| `get_marks(ax)` | Selected mark coordinates, full label text, reason, priority, label state, marker visibility | DataFrame |
| `mark_plotly(fig,max_labels=12,...)` | Add conservative editable Plotly labels; `highlight_mode` controls scatter focus | Figure |
| `profile_data(df)` | Per-column position, dtype, missingness, cardinality, finite numeric summaries | DataFrame |
| `flag_outliers(df,col,group_col=None,id_col=None,whis=1.5,min_group_size=4)` | Groupwise IQR candidates with original IDs, values and fences | DataFrame |
| `important_points(x,y,kind="line",max_points=6)` | Deterministic point selection; supports line, scatter, bar, density, hist | list of Point |
| `style_table(df,...)` | Jupyter/Pandas Styler display | Styler |
| `share_legend(fig,...)` | Collect axes legends into a figure legend | no value |
| `clean_pairplot(df,...)` | Create a Seaborn pairplot with controlled presentation | PairGrid |
| `format_number(value,fmt=None)` | Human-readable numeric labels with tiny nonzero values retained | str |
| `human_fmt(value,pos=None)` | Compact human-readable tick formatter | str |

Use `help(farinam_lab.function_name)` for exact current signatures and docstrings. The default mark budget is per Matplotlib axes and figure-wide for Plotly. Automatic compact line mode caps each panel at four extrema (at most two per series); use `highlight_mode="detail"` for additional candidates. Native objects retain their return types. No requirement to upload data or use an online service.


## 0.2 session and analysis API

| Function | Contract |
|---|---|
| `use(theme="auto", preset="clean", title=None, source=None, unit=None, direct_labels="auto", dpi=120, pandas_options=True, dual_svg=False)` | Explicit session defaults; clean/story/eda/paper presets; lightweight single-variant output by default |
| `reset()` / `with style(theme="light"):` | Restore baseline / temporary reversible theme |
| `show(data, x=None, y=None, hue=None, **options)` | dtype-driven plot; a feature list or no axes creates a bounded grid |
| `polish(ax_or_fig, kind=None, **options)` | Enhance supported native artists; does not reconstruct missing source data |
| `dumbbell(data, y, left, right, sort=True, focus=None, unit=None, title="auto", source=None, theme=None, palette=None, interactive=None, ax=None)` | One observed pair per distinct category |
| `pareto(data, x, y=None, top=10, focus=None, unit=None, title="auto", source=None, theme=None, palette=None, interactive=None, ax=None)` | Count/sum nonnegative values and cumulative share |
| `insights(ax_or_fig)` | Verified marks, statistics, comparison data; `.to_dict()` / `.to_markdown()` |
| `save(fig, path, preset=None, theme="current", dpi=None)` | Temporarily adjust size/theme for export, then restore |

For axes-level Seaborn calls use named-column lists on one axis, categorical
`sort` / `top` (negative selects bottom), `focus`, `ref`, `unit`, `title`,
`subtitle`, `source`, `stats`, `pct`, `pct_change`, `diff`, `direct_labels`,
`show_n`, and heatmap `mask_upper=True`. Some controls are chart-specific. For
`sort/top`, grouped Other is calculated from original rows using the same
estimator; explicitly focused categories remain alongside top k. Weighted ranking requires prior explicit aggregation. Percent changes
with a zero baseline raise. `diff` compares displayed hue estimates, not
matched individual observations. A date event or time range on x is supported. Histogram/KDE references and units correspond to the distribution data axis, not the frequency axis. Focused multi-series line percentage change is supported.

## Correlation and outlier review

See [0.6.0 upgrade](RELEASE_0.6.0.md) for `fl.corr`, `ax.fl.outliers`, `ax.fl.add_outliers`, consolidated registry, and review and persistence APIs.

## Intelligent ranking and direct outlier commands

See [0.7.0 upgrade](RELEASE_0.7.0.md) for all ranking options and `ax.fl.setup(outliers="add")` (silent registration), `view`, `registry`, and `summary`.

## Correlation and central outlier registry (0.7.0)

```python
fl.corr(df, method="pearson", triangle="lower", *, hide_diagonal=False, ax=None, **kwargs)
fl.outliers(*, dataset_id=None, min_count=1, view="rows", summary=False, export=None)
fl.review_outlier(dataset_id, row_key, *, status=None, notes=None)
fl.configure_outliers(path=None)
fl.clear_outliers(*, dataset_id=None)
```

The signatures above express the callable parameter contract, not executable calls containing a bare `*`. `corr` supports Pearson/Spearman/Kendall and lower/upper/full (None is also full). Explicit heatmap kwargs remain native. `outliers` gives one row per observation, or separate `view="details"` / `view="history"` detections; `summary=True` gives counts by dataset. `min_count` filters by distinct flagged variables. `export` writes CSV. Review status and notes do not change source data. `configure_outliers` opts into local JSON persistence; None disables writing, not the in-memory registry. `clear_outliers` explicitly clears registry records only (including persisted records if enabled); use with care.

Verified source Boxplots and unique stable dataset/row IDs are required for cross-session identity. Details/history rows contain prefixed source fields. Legacy wrapper top/Other aggregation is not the native `.fl.setup(top=...)` contract.
