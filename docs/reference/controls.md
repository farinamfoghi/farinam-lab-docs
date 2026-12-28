# Chart controls

Farinam Lab maintains native plotting calls and return values. This page documents legacy wrapper controls (e.g. `fl.sns.barplot(..., top=2)`), not the separate native accessor introduced later. **For 0.7.0 native ranking, see [native accessor](native-accessor.md) and [analysis workflows](../guides/analysis-workflows.md).** Wrapper `top=-2` and Other aggregation are different from `.fl.setup(bottom=2)`, which filters rendered bars without Other. The gallery documents each wrapped chart's native signature and links to the upstream parameter reference. Controls that require named source columns cannot infer raw records from artists.

| Control | Accepted values and behavior | Example |
|---|---|---|
| `highlights` | Boolean; default true. False leaves native geometry without automatic marks. | [Disable marks](../gallery/control-no-highlights.md) |
| `max_labels` | Nonnegative integer; maximum semantic candidates per axes, Plotly per figure. Visible labels may be fewer. Presets choose defaults. | [Two marks](../gallery/control-budget.md) |
| `highlight_mode` | `auto`, `focus`, `detail`. Focus emphasizes selected evidence without discarding observations; detail requests more candidates. | [Detailed changes](../gallery/control-change.md) |
| `show_report` | False by default; True or `"auto"` requests a collapsed notebook report where supported. Reports may also be obtained programmatically. | [Outlier report](../gallery/control-box-report.md) |
| `id_col` | Existing unique or nonunique source ID column for verified axes-level Seaborn boxplot matching; otherwise index used. | [Source IDs](../gallery/control-box-ids.md) |
| `x` / `y` lists | A list of names on one axis creates separately titled panels (named source DataFrame); numeric vectors retain native meaning. | [X panels](../gallery/control-panels.md), [Y panels](../gallery/control-panels-y.md) |
| `sort` | `True`, `"desc"`, `"asc"`, False; categorical bar/count rankings by rendered estimator. Native lineplot's sort remains native. | [Rank](../gallery/control-top-focus.md) |
| `top` | Positive integer for highest, negative for lowest; remaining source rows aggregated as Other. Explicitly focused categories remain alongside the requested k. | [Top + focus](../gallery/control-top-focus.md), [Bottom](../gallery/control-bottom.md) |
| `top_n` | Compatibility alias for top; mutually exclusive with top. | [Alias](../gallery/control-top-alias.md) |
| `focus` | Existing category or hue name, list of names, or mapping from name to explicit color; special `"outliers"` for boxplot. No invented categories. | [Color mapping](../gallery/control-top-focus.md), [Multiple series](../gallery/control-focused-change.md) |
| `ref` | Finite numeric target, `"mean"`, `"median"`, or dictionary of labels to values. Datetime x also accepts a date or labeled date pair. Distribution references use source data when available, otherwise weighted rendered geometry. | [Targets](../gallery/control-reference.md), [Dates](../gallery/control-date-events.md), [Histogram](../gallery/control-density.md) |
| `unit` | String representing the numeric metric, e.g. `"$"`, `"%"`, `"kg"`; does not rescale source values. Histogram and KDE units apply to distribution axis, not frequency. | [Currency histogram](../gallery/control-density.md) |
| `title` | String, `"auto"`, True, False, or None. Auto produces chart-specific verified titles; panel lists default to concise feature names. False suppresses generated titles. | [Titles](../gallery/control-titles.md), [Box title](../gallery/sns-boxplot.md) |
| `subtitle` | Text below the title; additional pad reserved. | [Subtitle](../gallery/control-titles.md) |
| `source` | Text footnote identifying dataset provenance. | [Source](../gallery/control-titles.md) |
| `stats` | Boolean; descriptive correlation for scatter/regplot, group tests only for supported categorical charts with SciPy. | [Correlation](../gallery/sns-scatterplot.md), [Independent groups](../gallery/control-stat-groups.md) |
| `pct` | True adds share of displayed nonnegative bar estimates. | [Share](../gallery/control-pct.md) |
| `pct_change` | True compares first and last displayed values on a line with a nonzero starting value. With focus, processes the selected line(s); ambiguous unselected multi-series input raises. | [Focused change](../gallery/control-focused-change.md) |
| `diff` | True compares two displayed hue estimates per category; not a paired raw-observation test. | [Group difference](../gallery/control-diff.md) |
| `direct_labels` | True, False, or `"auto"` (2–6 verifiable line series). Endpoint rail separates labels and removes redundant legend when series can be matched safely. | [Direct labels](../gallery/sns-lineplot.md) |
| `show_n` | Boolean for verified named-column box/violin sample counts; default true. | [Box counts](../gallery/control-box-ids.md) |
| `mask_upper` | Boolean for heatmap; masks upper triangle while preserving native mask. | [Matrix](../gallery/control-matrix-mask.md) |

## Session presets

```python
import farinam_lab as fl
fl.use(theme="auto", preset="story")
```

| Preset | Default marks (ordinary / box) | Style | Example |
|---|---:|---|---|
| clean | 12 / 18 | Adaptive; default | [Clean](../gallery/control-session.md) |
| story | 8 / 18 | Focus-first, subtle grid | [Story](../gallery/control-preset-story.md) |
| eda | 24 / 26 | Detail-first, more candidates | [EDA](../gallery/control-preset-eda.md) |
| paper | 8 / 14 | Compact text, 360 DPI export default | [Paper](../gallery/control-preset-paper.md) |

Explicit chart options override these defaults. `fl.use()` sets notebook-session defaults; `fl.save(preset="paper")` selects an export layout and is separate. `fl.style(...)` temporarily changes session settings. [Dark theme](../gallery/control-dark.md) is supported explicitly.

## Scope

All role-aware controls apply to relevant axes-level Seaborn charts; native `fl.polish` supports geometry-verifiable controls. Figure-level Seaborn, pyplot and Plotly wrappers support their documented semantic and layout behavior, not all source-aware controls. Unwrapped native functions are available as pass-through; no new Farinam semantics are implied. See [chart support](../CHART_SUPPORT.md).
