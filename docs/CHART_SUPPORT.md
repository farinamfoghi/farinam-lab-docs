# Chart support and semantics

| Visual | Semantic behavior |
|---|---|
| Bar/Countplot | Actual height/length; extrema and limited values. Equal bars are not arbitrarily ranked. No source-row guesses. |
| Histogram | Largest bin for bar and unfilled step geometry; stacked bar histograms use the actual full stack height. Horizontal and percent plots are supported; not all complex filled/stacked step geometries have reliable interpretable heights. |
| Line/Pointplot | Multi-line/long/narrow line charts default to compact max/min labels (at most four per panel, at most two per series); `detail` retains endpoints, changes and turning points. Explicit horizontal line orientation. |
| Scatter | Automatically use focus mode for dense/narrow/crowded plots: retain all points, mute the background, and highlight at most two actual extrema of the numeric metric, with compact text. Sparse/detail mode retains existing candidates. Date coordinates in the selected-mark report remain exact. |
| Strip/Swarm | Sparse/detail: group extrema and IQR candidates. Dense/focus: panel extrema with muted context. Dynamic swarm offsets resolve at renderer draw. |
| KDE | Peak of a plotted 1D density line or zero-baseline filled density, not raw counts. Bivariate densities and ambiguous stacked baselines are not guessed. |
| ECDF | Actual cumulative steps with cumulative value and observed metric. No ordinary time-series rise/fall interpretation. |
| Boxplot | One box or detail mode: rendered quartiles, median and extreme fliers. Multi-box auto: readable medians, outlier counts and verified source IDs where space permits; all native fliers remain visible and verified outliers are available in the report. |
| Heatmap | Small-matrix cell values or extrema, preserving existing labels. |
| Seaborn figure-level wrappers | Supported chart kinds per facet; native return types retained. |
| Plotly bar/scatter/line/ECDF | Actual trace values, bounded figure-wide labels and a smaller scatter budget in narrow facets; ECDF actual cumulative steps. Dense scatter panels use two compact extrema, keep native hover values and reduce other marker opacity; sparse panels keep detailed labels. Existing native marker text is not duplicated. WebGL scatter is also supported. |
| Plotly pie and small heatmap | Native label/percent or text template. |
| Plotly area/stackgroup, histogram, box, violin | Browser-computed or stacked geometry is not guessed. Native chart remains interactive without unsafe auto marks. |

## Important limitations

- The orange dot identifies selected candidates; some labels hide when insufficient space exists, rather than clipping or overlapping. Use `get_marks(ax)` after a draw to recover the full selected set.
- Matplotlib marks are reflowed at draw time; unselected glyphs or leader lines can still intersect labels.
- Plotly's client-side label collision is not guaranteed. Use `max_labels` or `highlights=False`.
- Data are not automatically cleaned, imputed or transformed. IQR identifies statistical candidates, not errors.
- Arbitrary 3D geometry, multivariate anomalies, unknown native axes, and exotic user-defined artists are not covered by the benchmark.

## Adaptive display

`highlight_mode="auto"` is the default. Use `highlight_mode="focus"` to request compact scatter or line highlights even for small plots, or `highlight_mode="detail"` for detailed marks and original opacity. `highlights=False` disables marks for a new chart. On existing Matplotlib axes, `annotate(ax, "scatter", max_labels=0)` clears the scatter layer and restores the opacity it changed. On Plotly, `mark_plotly(fig,max_labels=0)` clears generated scatter highlights and restores managed opacity.

The auto scatter threshold is 50 observations per panel, 15 in narrow panels, 4 in very narrow panels (compact labels only for fewer than 15), or (Matplotlib) a small cloud whose displayed points cluster in screen-space cells. Context opacity is 0.32 for dense/narrow panels and 0.46 for moderate density; lower existing opacity and custom per-point transparency are respected. These are conservative visualization heuristics, not statistical significance thresholds. A chart label is positioned to minimize covered background point centers, but absolute zero occlusion cannot be guaranteed.


## Adaptive layout and companion reports

The automatic sizing policy covers the Seaborn axes-level wrappers (including violin, boxen and rug), figure-level relplot/displot/catplot/lmplot/jointplot/clustermap/pairplot; the pyplot line/scatter/bar/hist wrappers and layout-only pie/box/violin/image/mesh/hexbin/stem/step/errorbar/stack/fill functions; and the supported Plotly Express wrappers. Sizes reflect chart role, categories, label length, orientation, facets and series within configurable bounds. Explicit native dimensions are not overridden. Unknown native functions and arbitrary custom artists are passed through, not claimed to be adaptively optimized.

Named-column axes-level Seaborn boxplots on linear metric scales get verified statistics and every outlier source identifier. Plotly browser-computed boxes and faceted Seaborn boxes do not automatically infer IDs; the independent `boxplot_report` helper is available instead. Companion detail tables are opt-in and collapsed, never automatically emitted. Small boxes show verified source IDs, counts, quartiles and whiskers as direct callouts when layout permits.

## Version 0.7.0 analysis controls

| Control | Supported scope | Semantic boundary |
|---|---|---|
| Correlation / axis masks | Native Seaborn heatmaps | Recognition requires symmetric labeled numeric matrix; explicit options and existing masks preserved. |
| Native top/bottom | Ordinal categorical bar/count geometry | Rank rendered finite estimates; no Other, no re-estimation. |
| Top/bottom labels | Native bar/count/line/scatter | Keep all currently visible geometry; fewer labels may fit. |
| Hue filtering/ranking | Uniquely identifiable categorical bar/count/line/scatter series | Require verified source and metric when ranking hue; no weighted/continuous/ambiguous inference. |
| Outlier registration | Named source Seaborn axes-level boxplot with linear metric scale and verified statistics | One registry row per observation; no data deletion or cleaning; command path without widgets. |

[Worked examples and troubleshooting](guides/analysis-workflows.md).


## Notebook layouts and decision charts in 0.8.3

| Task | Use | Limit |
|---|---|---|
| Put several charts in one cell | `fl.at(row, col)` | Positions start at 1. The next cell starts a new figure. |
| Keep a dashboard for editing | `g = fl.grid()` and `g(row, col)` | Explicit dimensions or a named mosaic keep a fixed shape. |
| Rank grouped bars in either orientation | `fl.setup(top=5, sort="desc")` | Each group keeps its own descending order. [Examples](RELEASE_0.8.3.md) |
| Rank one chart | Call `fl.setup(sort=True, top=5)` after plotting in the same notebook cell | With auto-apply enabled, this affects the active figure. A settings-only cell changes notebook defaults. |
| Choose a decision chart | [Waterfall, funnel, bullet or control](guides/v080-preview.md) | Check stage order, whether targets are positive before reading percentages and the meaning of control limits before interpreting the plot. |

[Worked grid examples and label settings](RELEASE_0.8.1.md)
