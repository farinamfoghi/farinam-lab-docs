# Public functions and records

The legacy signatures below were generated from the installed API; the 0.7.0 additions are checked against the candidate public callable signatures. Every entry links to an executed example; common chart controls are documented [separately](controls.md). For return contracts also see the [concise API overview](../API.md).

## Point

```python
Point(index: int, x: Any, y: Any, reason: str, priority: int) -> None
```

| Argument | Meaning |
|---|---|
| `index` | Source position of Point. |
| `x` | Horizontal data variable or coordinates. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `reason` | Semantic reason for selecting a mark. |
| `priority` | Candidate ordering priority (lower is stronger). |

Examples: [Select actual important observations](../gallery/helper-points.md)

## important_points

```python
important_points(x: Sequence, y: Sequence, *, kind='line', max_points=6)
```

| Argument | Meaning |
|---|---|
| `x` | Horizontal data variable or coordinates. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `kind` | Chart role, or autodetect when supported by the function. |
| `max_points` | Maximum candidate points. |

Examples: [Select actual important observations](../gallery/helper-points.md)

## flag_outliers

```python
flag_outliers(df, col, group_col=None, id_col=None, whis=1.5, *, min_group_size=4)
```

| Argument | Meaning |
|---|---|
| `df` | Source DataFrame; not modified. |
| `col` | Existing numeric source column. |
| `group_col` | Optional grouping column for independent outlier fences. |
| `id_col` | Source identifier column. If omitted, use the index. |
| `whis` | IQR whisker multiplier or supported percentile pair for box statistics. |
| `min_group_size` | Minimum number of valid observations to consider an IQR group. |

Examples: [Find IQR candidates by group](../gallery/helper-outliers.md)

## profile_data

```python
profile_data(df)
```

| Argument | Meaning |
|---|---|
| `df` | Source DataFrame; not modified. |

Examples: [Profile column quality](../gallery/helper-profile.md)

## PALETTE

Immutable default color tuple. Example: [Numeric formatting and palette](../gallery/helper-format.md).

## setup_notebook

```python
setup_notebook(dpi=120, *, pandas_options=True, theme='auto', dual_svg=True, font=None)
```

| Argument | Meaning |
|---|---|
| `dpi` | Resolution in dots per inch; save(None) uses appropriate default. |
| `pandas_options` | Apply reversible notebook Pandas display preferences. |
| `theme` | auto/light/dark for session; current/light/dark for export. |
| `dual_svg` | Opt in to dual-appearance SVG formatting where supported. |
| `font` | See the linked example and native type signature. |

Examples: [Configure and restore the notebook session](../gallery/helper-reset.md)

## reset_notebook

```python
reset_notebook()
```

Examples: [Configure and restore the notebook session](../gallery/helper-reset.md)

## format_number

```python
format_number(value, fmt=None)
```

| Argument | Meaning |
|---|---|
| `value` | Numeric value or, for boxplot_report, the source metric column. |
| `fmt` | Formatting specification or callable as supported by the helper. |

Examples: [Format values without losing tiny nonzero data](../gallery/helper-format.md)

## human_fmt

```python
human_fmt(value, pos=None)
```

| Argument | Meaning |
|---|---|
| `value` | Numeric value or, for boxplot_report, the source metric column. |
| `pos` | Tick formatter callback position; not used for numeric value. |

Examples: [Format values without losing tiny nonzero data](../gallery/helper-format.md)

## Mark

```python
Mark(x: Any, y: Any, label: str, reason: str, priority: int = 0, offset_source: Any = None, display_label: str | None = None, series: str | None = None, color: Any = None, side: str | None = None) -> None
```

| Argument | Meaning |
|---|---|
| `x` | Horizontal data variable or coordinates. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `label` | Optional reference text. |
| `reason` | Semantic reason for selecting a mark. |
| `priority` | Candidate ordering priority (lower is stronger). |
| `offset_source` | Optional artist reference used to resolve dynamic point offsets. |
| `display_label` | Optional concise on-chart text. |
| `series` | Number of visible series; Mark stores its series label. |
| `color` | Matplotlib color specification; None uses theme accent. |
| `side` | Optional preferred marker-label side. |

Examples: [Format values without losing tiny nonzero data](../gallery/helper-format.md)

## annotate

```python
annotate(ax, kind='line', *, max_labels=12, fmt=None, stat=None, horizontal=False, hist_multiple=None, highlight_mode='auto')
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |
| `kind` | Chart role, or autodetect when supported by the function. |
| `max_labels` | Maximum automatic candidate marks. |
| `fmt` | Formatting specification or callable as supported by the helper. |
| `stat` | Native plotted statistic where needed to interpret axes. |
| `horizontal` | Whether the numeric metric runs horizontally. |
| `hist_multiple` | Native histogram grouping mode, e.g. stack. |
| `highlight_mode` | auto, focus, detail. |

Examples: [Add semantic marks to an existing line](../gallery/helper-annotate.md)

## get_marks

```python
get_marks(ax)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |

Examples: [Inspect selected mark states](../gallery/helper-marks.md)

## get_chart_report

```python
get_chart_report(ax)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |

Examples: [Retrieve all semantic candidates](../gallery/helper-chart-report.md)

## make_grid

```python
make_grid(nrows=1, ncols=1, figsize=None, **kwargs)
```

| Argument | Meaning |
|---|---|
| `nrows` | Number of subplot rows. |
| `ncols` | Number of subplot or legend columns. |
| `figsize` | Explicit figure size in inches; None uses adaptive layout. |
| `kwargs` | Additional native keyword arguments. |

Examples: [Build a composition with shared legend](../gallery/helper-grid.md)

## style_ax

```python
style_ax(ax, title=None, subtitle=None, xlabel=None, ylabel=None, source=None, compact_y=False, compact_x=False, rotate_x=None)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |
| `title` | Custom title or auto where supported; style_ax always accepts text. |
| `subtitle` | Optional secondary explanatory text. |
| `xlabel` | Override x-axis caption. |
| `ylabel` | Override y-axis caption. |
| `source` | Optional source footnote. |
| `compact_y` | Format y-axis numeric ticks compactly. |
| `compact_x` | Format x-axis numeric ticks compactly. |
| `rotate_x` | Rotation of x tick labels in degrees. |

Examples: [Style native axes and label bars](../gallery/helper-styling.md)

## label_bars

```python
label_bars(ax, fmt=None, pct=False, hide_zero=True, label_type='edge', fontsize=9, padding=3, expand=0.14, *, max_labels=14, highlight=True)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |
| `fmt` | Formatting specification or callable as supported by the helper. |
| `pct` | Interpret values as percentages for label_bars. |
| `hide_zero` | Suppress zero bar labels. |
| `label_type` | edge or center; native centered labels use bar_label. |
| `fontsize` | Text size in points. |
| `padding` | Label offset in points. |
| `expand` | Legacy compatibility argument; no additional axis expansion guaranteed. |
| `max_labels` | Maximum automatic candidate marks. |
| `highlight` | Enable semantic emphasis. |

Examples: [Style native axes and label bars](../gallery/helper-styling.md)

## add_refline

```python
add_refline(ax, value, axis='y', label=None, color=None, ls='--', lw=1.3, *, show_value=True)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |
| `value` | Numeric value or, for boxplot_report, the source metric column. |
| `axis` | x or y. |
| `label` | Optional reference text. |
| `color` | Matplotlib color specification; None uses theme accent. |
| `ls` | Reference line style. |
| `lw` | Reference line width. |
| `show_value` | Append the measured reference value to its label. |

Examples: [Style native axes and label bars](../gallery/helper-styling.md)

## share_legend

```python
share_legend(fig, loc='outside lower center', ncols=None)
```

| Argument | Meaning |
|---|---|
| `fig` | Matplotlib Figure (or Plotly Figure for Plotly-specific helpers). |
| `loc` | Native legend location. |
| `ncols` | Number of subplot or legend columns. |

Examples: [Build a composition with shared legend](../gallery/helper-grid.md)

## clean_pairplot

```python
clean_pairplot(df, vars=None, hue=None, corner=True, **kwargs)
```

| Argument | Meaning |
|---|---|
| `df` | Source DataFrame; not modified. |
| `vars` | Numeric feature list; default selects numeric columns. |
| `hue` | Optional grouping/series column. |
| `corner` | Use lower-triangle pair grid. |
| `kwargs` | Additional native keyword arguments. |

Examples: [Create a readable pair grid](../gallery/helper-clean-pairplot.md)

## style_table

```python
style_table(df, caption=None, fmt=None, bar_cols=None, hide_index=False)
```

| Argument | Meaning |
|---|---|
| `df` | Source DataFrame; not modified. |
| `caption` | Optional table caption. |
| `fmt` | Formatting specification or callable as supported by the helper. |
| `bar_cols` | Columns receiving in-cell bars. |
| `hide_index` | Hide index in rendered Styler. |

Examples: [Create a presentation-ready table](../gallery/helper-table.md)

## BoxplotReport

```python
BoxplotReport(summary: pandas.core.frame.DataFrame, outliers: pandas.core.frame.DataFrame, metric: str | None, id_source: str, status: str, group: str | None = None, hue: str | None = None) -> None
```

| Argument | Meaning |
|---|---|
| `summary` | Verified group statistics table. |
| `outliers` | Verified outlier record table. |
| `metric` | Original numeric feature name. |
| `id_source` | Source identifier provenance. |
| `status` | Verification or unavailability status. |
| `group` | Optional categorical grouping column. |
| `hue` | Optional grouping/series column. |

Examples: [Calculate exact boxplot statistics independently](../gallery/helper-box-report.md)

## boxplot_report

```python
boxplot_report(data, value, group=None, *, hue=None, id_col=None, whis=1.5, order=None, hue_order=None)
```

| Argument | Meaning |
|---|---|
| `data` | Source data, normally a pandas DataFrame. |
| `value` | Numeric value or, for boxplot_report, the source metric column. |
| `group` | Optional categorical grouping column. |
| `hue` | Optional grouping/series column. |
| `id_col` | Source identifier column. If omitted, use the index. |
| `whis` | IQR whisker multiplier or supported percentile pair for box statistics. |
| `order` | Explicit categorical order. |
| `hue_order` | Explicit hue order. |

Examples: [Calculate exact boxplot statistics independently](../gallery/helper-box-report.md)

## get_boxplot_report

```python
get_boxplot_report(ax)
```

| Argument | Meaning |
|---|---|
| `ax` | Matplotlib Axes. |

Examples: [Request the complete outlier table](../gallery/control-box-report.md)

## LayoutPolicy

```python
LayoutPolicy(min_width: float = 5.2, max_width: float = 12.5, min_height: float = 3.8, max_height: float = 10.0, base_height: float = 4.65, category_space: float = 0.52, label_space: float = 0.065, tick_char_inches: float = 0.075, dense_tick_angle: float = 45.0, legend_space: float = 0.2, facet_gap: float = 0.35, plotly_pixels_per_inch: float = 92.0, box_width: float = 0.56, grouped_box_width: float = 0.72, max_inline_vector_points: float = 8000) -> None
```

| Argument | Meaning |
|---|---|
| `min_width` | Lower width bound in inches. |
| `max_width` | Upper width bound in inches. |
| `min_height` | Lower height bound in inches. |
| `max_height` | Upper height bound in inches. |
| `base_height` | Reference panel height in inches. |
| `category_space` | Width increment per category. |
| `label_space` | Height increment for label density. |
| `tick_char_inches` | Sizing coefficient for long tick strings. |
| `dense_tick_angle` | Rotation of dense x ticks in degrees. |
| `legend_space` | Legend sizing allowance. |
| `facet_gap` | Additional gap per subplot boundary. |
| `plotly_pixels_per_inch` | Plotly size conversion coefficient. |
| `box_width` | Default ungrouped box width. |
| `grouped_box_width` | Default grouped box width. |
| `max_inline_vector_points` | Threshold for choosing rasterized display in eligible dense charts. |

Examples: [Change the bounded layout policy](../gallery/helper-layout.md)

## configure_layout

```python
configure_layout(**changes)
```

| Argument | Meaning |
|---|---|
| `changes` | Keyword overrides from Session or LayoutPolicy, depending on helper. |

Examples: [Change the bounded layout policy](../gallery/helper-layout.md)

## reset_layout_policy

```python
reset_layout_policy()
```

Examples: [Inspect policy and calculate dimensions](../gallery/helper-layout-report.md)

## get_layout_policy

```python
get_layout_policy()
```

Examples: [Inspect policy and calculate dimensions](../gallery/helper-layout-report.md)

## content_size

```python
content_size(kind='line', *, x_categories=0, y_categories=0, x_label_chars=0, y_label_chars=0, series=1, rows=1, cols=1)
```

| Argument | Meaning |
|---|---|
| `kind` | Chart role, or autodetect when supported by the function. |
| `x_categories` | Number of distinct x categories. |
| `y_categories` | Number of distinct y categories. |
| `x_label_chars` | Longest x tick label character count. |
| `y_label_chars` | Longest y tick label character count. |
| `series` | Number of visible series; Mark stores its series label. |
| `rows` | Panel rows. |
| `cols` | Panel columns. |

Examples: [Inspect policy and calculate dimensions](../gallery/helper-layout-report.md)

## mark_plotly

```python
mark_plotly(fig, *, max_labels=12, role=None, ecdfnorm='probability', highlight_mode=None)
```

| Argument | Meaning |
|---|---|
| `fig` | Matplotlib Figure (or Plotly Figure for Plotly-specific helpers). |
| `max_labels` | Maximum automatic candidate marks. |
| `role` | Semantic Plotly trace role; None infers supported role. |
| `ecdfnorm` | ECDF native normalization kind. |
| `highlight_mode` | auto, focus, detail. |

Examples: [Mark existing native Plotly traces](../gallery/helper-plotly-mark.md)

## get_plotly_report

```python
get_plotly_report(fig)
```

| Argument | Meaning |
|---|---|
| `fig` | Matplotlib Figure (or Plotly Figure for Plotly-specific helpers). |

Examples: [Read Plotly semantic candidates](../gallery/helper-plotly-report.md)

## sns

Local native facade. [Wrapped charts and examples](../gallery/index.md#seaborn-charts).

## plt

Local native facade. [Wrapped charts and examples](../gallery/index.md#matplotlib-charts).

## px

Local native facade. [Wrapped charts and examples](../gallery/index.md#plotly-charts).

## use

```python
use(*, theme: Literal['auto', 'light', 'dark'] = 'auto', preset: str = 'clean', title: str | bool | None = None, source: str | None = None, unit: str | None = None, direct_labels: str | bool = 'auto', dpi: float = 120, pandas_options: bool = True, dual_svg: bool = False, font: str | None = None) -> farinam_lab.session.Session
```

| Argument | Meaning |
|---|---|
| `theme` | auto/light/dark for session; current/light/dark for export. |
| `preset` | Session clean/story/eda/paper; export preset paper/slide/social. |
| `title` | Custom title or auto where supported; style_ax always accepts text. |
| `source` | Optional source footnote. |
| `unit` | Displayed metric unit. |
| `direct_labels` | True, False or auto for eligible lines. |
| `dpi` | Resolution in dots per inch; save(None) uses appropriate default. |
| `pandas_options` | Apply reversible notebook Pandas display preferences. |
| `dual_svg` | Opt in to dual-appearance SVG formatting where supported. |
| `font` | See the linked example and native type signature. |

Examples: [Choose dark notebook appearance](../gallery/control-dark.md), [Story preset](../gallery/control-preset-story.md), [EDA preset](../gallery/control-preset-eda.md), [Paper preset](../gallery/control-preset-paper.md), [Session defaults and temporary style](../gallery/control-session.md)

## reset

```python
reset() -> None
```

Examples: [Configure and restore the notebook session](../gallery/helper-reset.md)

## style

```python
style(**changes: Any) -> Iterator[farinam_lab.session.Session]
```

| Argument | Meaning |
|---|---|
| `changes` | Keyword overrides from Session or LayoutPolicy, depending on helper. |

Examples: [Session defaults and temporary style](../gallery/control-session.md)

## polish

```python
polish(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure, *, kind: str | None = None, **options)
```

| Argument | Meaning |
|---|---|
| `ax_or_fig` | Matplotlib Axes or Figure containing panels. |
| `kind` | Chart role, or autodetect when supported by the function. |
| `options` | Supported chart controls listed in the control reference. |

Examples: [Enhance an existing native Matplotlib chart](../gallery/helper-polish.md)

## show

```python
show(data: pandas.core.frame.DataFrame, x=None, y=None, hue=None, **options)
```

| Argument | Meaning |
|---|---|
| `data` | Source data, normally a pandas DataFrame. |
| `x` | Horizontal data variable or coordinates. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `hue` | Optional grouping/series column. |
| `options` | Supported chart controls listed in the control reference. |

Examples: [Automatic feature selection](../gallery/helper-show.md), [Bounded DataFrame overview](../gallery/helper-overview.md)

## dumbbell

```python
dumbbell(data: pandas.core.frame.DataFrame, y: str, left: str, right: str, *, sort: bool = True, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)
```

| Argument | Meaning |
|---|---|
| `data` | Source data, normally a pandas DataFrame. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `left` | Column of left/before values. |
| `right` | Column of right/after values. |
| `sort` | Whether to order categories by displayed metric. |
| `focus` | Explicit category or hue label(s), optionally mapped to colors. |
| `unit` | Displayed metric unit. |
| `title` | Custom title or auto where supported; style_ax always accepts text. |
| `ax` | Matplotlib Axes. |

Examples: [Compare before and after](../gallery/helper-dumbbell.md)

## pareto

```python
pareto(data: pandas.core.frame.DataFrame, x: str, y: str | None = None, *, top: int = 10, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)
```

| Argument | Meaning |
|---|---|
| `data` | Source data, normally a pandas DataFrame. |
| `x` | Horizontal data variable or coordinates. |
| `y` | Vertical data variable or coordinates; in dumbbell, category column. |
| `top` | Number of categories before Other. |
| `focus` | Explicit category or hue label(s), optionally mapped to colors. |
| `unit` | Displayed metric unit. |
| `title` | Custom title or auto where supported; style_ax always accepts text. |
| `ax` | Matplotlib Axes. |

Examples: [Prioritize contribution](../gallery/helper-pareto.md)

## insights

```python
insights(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure) -> farinam_lab.insight_report.InsightReport
```

| Argument | Meaning |
|---|---|
| `ax_or_fig` | Matplotlib Axes or Figure containing panels. |

Examples: [Get machine-readable chart insights](../gallery/helper-insights.md)

## InsightReport

```python
InsightReport(panels: list[dict[str, typing.Any]]) -> None
```

| Argument | Meaning |
|---|---|
| `panels` | One result dictionary per panel. |

Methods: `to_dict()` returns structured panels; `to_markdown()` renders a text report. Use `insights(ax)` to draw pending marks before collecting the report.

Examples: [Get machine-readable chart insights](../gallery/helper-insights.md)

## save

```python
save(fig: matplotlib.figure.Figure, path: str | pathlib._local.Path, *, preset: str | None = None, theme: str = 'current', dpi: float | None = None) -> pathlib._local.Path
```

| Argument | Meaning |
|---|---|
| `fig` | Matplotlib Figure (or Plotly Figure for Plotly-specific helpers). |
| `path` | Local export destination, with format extension. |
| `preset` | Session clean/story/eda/paper; export preset paper/slide/social. |
| `theme` | auto/light/dark for session; current/light/dark for export. |
| `dpi` | Resolution in dots per inch; save(None) uses appropriate default. |

Examples: [Export a paper-quality PNG](../gallery/helper-export.md)

## grid

```python
grid(*args, rows=None, cols=None, row=None, col=None, share_x=False, share_y=False, size='auto')
```

| Argument | Meaning |
|---|---|
| `args` | See the linked example and native type signature. |
| `rows` | Panel rows. |
| `cols` | Panel columns. |
| `row` | See the linked example and native type signature. |
| `col` | Existing numeric source column. |
| `share_x` | See the linked example and native type signature. |
| `share_y` | See the linked example and native type signature. |
| `size` | See the linked example and native type signature. |

[Native grid examples](../guides/native-gallery.md).

## corr, outliers, review_outlier, configure_outliers, clear_outliers

```python
fl.corr(df, method="pearson", triangle="lower", *, hide_diagonal=False, ax=None, **kwargs)
fl.outliers(*, dataset_id=None, min_count=1, view="rows", summary=False, export=None)
fl.review_outlier(dataset_id, row_key, *, status=None, notes=None)
fl.configure_outliers(path=None)
fl.clear_outliers(*, dataset_id=None)
```

The signatures above express the callable parameter contract, not executable calls containing a bare `*`. `corr` supports Pearson/Spearman/Kendall and lower/upper/full (None is also full). Explicit heatmap kwargs remain native. `outliers` gives one row per observation, or separate `view="details"` / `view="history"` detections; `summary=True` gives counts by dataset. `min_count` filters by distinct flagged variables. `export` writes CSV. Review status and notes do not change source data. `configure_outliers` opts into local JSON persistence; None disables writing, not the in-memory registry. `clear_outliers` explicitly clears registry records only (including persisted records if enabled); use with care.

Verified source Boxplots and unique stable dataset/row IDs are required for cross-session identity. Details/history rows contain prefixed source fields. Legacy wrapper top/Other aggregation is not the native `.fl.setup(top=...)` contract.

Executed example: [analysis workflows](../guides/analysis-workflows.md).
