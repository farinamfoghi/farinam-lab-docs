# Native chart accessor

Available in 0.3.0. Import once, draw with the original library, then enhance the result.

```python
import farinam_lab as fl
import seaborn as sns
ax = sns.barplot(data=df, x="region", y="sales", errorbar=None)
ax.fl.setup()  # returns the original Axes, not a wrapped chart
```

[Executed native gallery](../guides/native-gallery.md) · [Quickstart](../QUICKSTART.md)

`setup()` operates on a native Matplotlib Axes or Figure, Seaborn Grid (including JointGrid and ClusterGrid), Pandas Matplotlib plot, or Plotly Figure. It registers a read-only accessor. Import before plotting so supported Seaborn calls can retain verified source bindings and explicit heatmap options; plotting estimates and native return types remain unchanged. Repeated setup replaces the preceding presentation changes.

## Signatures and examples

| Parameter | Accepted values and example | Meaning |
|---|---|---|
| `kind` | `"bar"`, `"count"`, `"hist"`, `"line"`, `"point"`, `"scatter"`, `"categorical"`, `"box"`, `"violin"`, `"heatmap"`, `"density"`, `"ecdf"` | Override inferred Matplotlib geometry if ambiguous. |
| `show_marker` | `"all"` (default), `False`, `"none"`, `"max"`, `["max","min"]`, `"outliers"`, `["West","East"]`, `{"West":"{value} ({pct})"}` | Select analytical callouts; names must exist. Templates can also be callables taking a stats dictionary. |
| `marker_mode` | `"auto"`, `"focus"`, `"detail"` | Select bounded or fuller annotation detail. |
| `max_labels` | `None`, `4`, `0` | Override the default label budget. |
| `box_stats` | `"all"`, `"median"`, `False` | Structural box statistics and outliers, median and outliers, or disable. |
| `x_marker`, `y_marker` | `"max"`, `["min","max"]`, `{"West":"red"}`, numeric coordinates, `{"2026-06-01":"purple"}` | Explicit plotted-point highlights where matching geometry exists. |
| `color`, `bar_color`, `line_color`, `point_color`, `box_color` | `"blue"`, `["blue","green"]`, `{"West":"red"}`, `"#2166AC"` | Recolor relevant data artists; mapping highlights named groups and mutes remaining groups. Grouped bars accept category or verified hue labels. |
| `palette`, `alpha` | `"viridis"`, `["red","blue"]`, `alpha=.6` | Cycle a palette or adjust opacity. |
| `focus` | `"Online"`, `["Online","Retail"]`, `{"Online":"red"}` | Explicit group selection, including focused line change. |
| `horiz_line`, `vert_line` | `50`, `"mean"`, `"median"`, `"2026-06-01"`, `(20,40)`, `[20,40]`, `{"Target":50,"Range":(40,60)}` | Value/benchmark lines, event dates and shaded spans; statistical distribution references use the distribution axis. |
| `note` | `"Illustrative data"`, `{"Launch":("2026-06-01",50)}` | Corner note or data-position callout. |
| `size` | `"auto"`, `None`, `"small"`, `"medium"`, `"wide"`, `"tall"`, `"square"`, `"slide"`, `(9,5)` | Adaptive or explicitly sized chart in inches (Plotly converted to pixels). |
| `x_lim`, `y_lim` | `(0,100)`, `"zero"` | Axis limits or zero origin. |
| `x_scale`, `y_scale` | `"linear"`, `"log"`, `"symlog"` | Native scale. Plotly does not have symlog. |
| `invert_x`, `invert_y` | `True`, `False`, `None` | Axis direction. |
| `unit`, `x_unit`, `y_unit` | `"$"`, `"%"`, `"kg"` | Primary metric axis or explicit axis units. Histogram/KDE units belong to data, not count/density. |
| `compact`, `decimals`, `rotate_x` | `"auto"`, `True`, `False`; `decimals=1`; `rotate_x=45` | Compact notation, numeric precision and tick rotation. |
| `title`, `subtitle` | text, `"auto"` / `True` for title, `True` for automatic subtitle | Verified chart-specific wording or explicit text. |
| `source`, `x_label`, `y_label` | strings | Footer and custom axis labels. |
| `theme`, `preset` | `"auto"`, `"light"`, `"dark"`; `"clean"`, `"story"`, `"eda"`, `"paper"` | Local appearance, mark budget and paper export settings. |
| `legend` | `"auto"`, `"direct"`, `"top"`, `"outside"`, `"shared"` (native figures/grids), `True`, `False`, `None` | Direct line endpoints or native legend layout. |
| `spines`, `grid` | `"clean"`, `"all"`, `"none"`; `"x"`, `"y"`, `"both"`, `False` | Structural lines and grid visibility. |
| `font`, `font_size` | installed family name, e.g. `"Arial"`; `font_size=10` | Local typography; automatic installed-family discovery and glyph fallback with DejaVu Sans. |
| `rtl` | `"auto"`, `True`, `False` | Persian/Arabic reshaping where the optional RTL dependencies are installed. |
| `stats` | `True` | Scatter correlation/regression or supported, verified group tests. |
| `pct`, `pct_change`, `diff` | `True` | Nonnegative rendered shares, line changes for up to four series or the leading eligible series, differences for complete hue pairs in supported charts. |
| `sort` | `True`, `"asc"`, `"desc"` | Reorder simple bars without changing their values; omit unused categorical levels. |
| `mask_upper`, `mask_lower`, `hide_diagonal` | Boolean (default False) | Compose with existing masks; hide cells and owned labels. |
| `correlation` | `"auto"`, True, False | Recognize, force or disable correlation defaults. |
| `top`, `bottom` | Positive integer or None | Rank finite rendered categorical bar/count values; preserve original estimates. |
| `top_labels`, `bottom_labels` | Positive integer or None | Select numerical annotations; keep all currently visible observations. |
| `highlight` | Boolean (default False) | Emphasize selected annotations. |
| `hue_include`, `hue_exclude` | Group name or list/tuple of names | Retain/exclude identifiable categorical hue groups. |
| `top_hue`, `bottom_hue`, `hue_rank_by` | Positive integer or None; mean/sum/count/median | Rank source hue groups by explicit or recoverable metric. |
| `rank_scope` | auto / global / within_hue / within_x | Auto ranks grouped bars within each category. [Examples](../RELEASE_0.8.3.md) |
| `dataset_id`, `id_col` | Stable dataset name; source ID column | Stable row identity for verified outlier review. |
| `outliers`, `outlier_rows` | add/view/registry/summary/None; zero-based list or tuple | Direct outlier actions; add silently; optional subset of chart outlier table. |
| `outlier_actions` | False or True | Opt-in widget actions only; not required. |
| `show_n`, `data`, `id_col` | `"auto"`, `True`, `False`; `data=df`; `id_col="order_id"` | Verified source observations and source IDs, notably for boxes. |
| `x`, `y`, `hue`, `whis` | source names and `whis=1.5` | Explicit source binding when axis labels are insufficient. Match the actual plotted subset and whisker rule. |

Template placeholders: `{name}`, `{value}`, `{max}`, `{min}`, `{mean}`, `{median}`, `{pct}`, `{delta}`, `{n}`, `{x}`, `{y}`. Only verified fields can be used; unavailable fields raise an error instead of inventing source facts.

For a native line, `show_marker={"North": "Peak {max}"}` labels only the actual maximum. A template with `{value}` or `{y}` is evaluated separately at each selected point. Explicit `x_marker` or `y_marker` selections replace automatic callouts at identical coordinates.

On a multi-axes Figure, FacetGrid or JointGrid, use `title`, `subtitle`, `source` and `legend="shared"` once on the parent. Panel titles remain native. See the [0.3.1 visual audit](../RELEASE_0.3.1.md).

## Examples

```python
ax = sns.boxplot(data=df, x="region", y="sales")
ax.fl.setup(data=df, id_col="order_id", title="auto", box_stats="all")
ax.fl.report()  # summary + outlier IDs

ax = sns.lineplot(data=monthly, x="date", y="sales", hue="channel")
ax.fl.setup(line_color={"Online":"red"}, pct_change=True, legend="direct",
           vert_line={"Launch":"2026-04-01", "Promo":("2026-04-01","2026-05-01")})

ax = sns.histplot(data=df, x="price", bins=12)
ax.fl.setup(unit="$", vert_line="median", data=df, title="auto")
```

## Side-by-side native charts

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="region", y="sales", ax=g(1,1))
g(1,1).fl.setup(title="Sales", color={"West":"red"})
sns.histplot(data=df, x="price", ax=g(row=1,col=2))
g.fl.setup(title="Overview", subtitle="Two views", source="Demo", hide_empty=True)
g.fl.save("overview.png", theme="light")
```

Also `fl.grid(3)`, `fl.grid(2,2)`, `fl.grid("AB / CC")` (named mosaic: `g("A")`), `share_x=True`, `share_y=True`, and `size=(10,6)`. Panel numbers are one-based; `g(1)` selects the first panel; `g.fig` is the original Figure. Grid setup preserves already individually configured panels, enhances remaining drawn panels, can share legends, and hides empty panels.

## Methods

- `ax.fl.setup(...)` returns the exact native object.
- `ax.fl.reset()` restores accessor-owned presentation and removes its artists.
- `ax.fl.report()` returns a mark DataFrame or a verified BoxplotReport; grids yield per-panel reports.
- `ax.fl.insights().to_markdown()` or `.to_dict()` return report data; Matplotlib draws before collection.
- `ax.fl.save("chart.png", preset="slide", theme="light", dpi=300)` exports; also `paper`, `social`, `current` theme, and Plotly HTML. Plotly image export requires a working Kaleido/Chrome installation.

## Boundaries and verification

Post-render geometry cannot tell how an arbitrary artist was originally computed. Native ambiguous types should use `kind`. A native box can expose its plotted quartiles, whiskers and fliers; it cannot reveal exact source IDs or sample counts without matching source data. Native Plotly histograms, boxes and violins often calculate geometry in the browser, so raw bin heights and quartiles are not guessed. Plotly supports `stats=True` for actual numerical scatter pairs and raw box/violin observations (group tests require SciPy); `diff=True` for two matched, unstacked bar series or matched raw box groups; and explicit `x_marker` / `y_marker` for actual bar, scatter and line coordinates. Missing, ambiguous, stacked or precomputed source information is rejected rather than fabricated. Plotly direct labels are staggered, not renderer-collision guaranteed; native Matplotlib reflows eligible callouts on draw. Explicit limits take priority, and crowded figures may omit lower-priority labels rather than create overlaps. Native figures with a custom size are preserved when distinguishable from the RC default; Matplotlib does not record whether an explicit size equals that default. The wheel includes Farinam Sans, a compact Inter-derived SIL OFL 1.1 subset with Regular and Bold faces; installed Inter is preferred, and DejaVu Sans and platform fonts cover additional glyphs and scripts. Browser Plotly fonts depend on client availability.

### Plotly native analytical overlays

```python
import plotly.express as px
fig = px.scatter(df, x="visits", y="sales")
fig.fl.setup(stats=True, x_marker={"max": "red"})
fig.fl.insights()
```

```python
import plotly.graph_objects as go
fig = go.Figure([
    go.Bar(x=["East", "West"], y=[10, 20], name="Before"),
    go.Bar(x=["East", "West"], y=[12, 15], name="After"),
])
fig.update_layout(barmode="group")
fig.fl.setup(diff=True, show_marker=False)
```

The differences compare the second displayed series with the first, by category;
the report retains both values, absolute delta and relative lift. Raw
box/violin group tests assume independent groups. Browser-rendered text
positioning may differ with viewport size.

## Version 0.7.0 workflows

[0.7.0 hands-on analysis workflows](../guides/analysis-workflows.md). `ax.fl.outliers()` returns verified chart-level detections; `ax.fl.add_outliers(rows=None)` adds them to the central registry. Reset restores presentation only, not the registry. Re-run setup with desired options together, since repeated setup starts from original chart geometry.
