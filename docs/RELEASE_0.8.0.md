# Chart changes included in Farinam Lab 0.8.1

The chart features developed during the 0.8 preview shipped together with the [notebook updates in 0.8.1](RELEASE_0.8.1.md). Install 0.8.1 to run both sets of examples.

## Notebook defaults

Use `fl.setup()` once for Atelier colors, or pass a named palette, a color list or a custom dictionary. Set `auto=False` for explicit styling. Local settings take precedence and `fl.reset()` restores the session defaults.

## Chart selection and reporting

- Use `fl.hint(df)` for chart suggestions based on your columns.
- Explain changes with a waterfall, compare conversion rates with a funnel, track targets with bullet charts and review process variation with control charts.
- Style stacked bars, donuts, grids, violin plots, boxen plots, areas, steps and error bars through the existing accessor.

## Visual refinements

- Grouped boxplots show medians and verified outlier IDs by default. Category ticks show valid sample counts when the source is verified. Request `show_marker="full"` for all five summary statistics. A single box keeps the detailed labels.
- On dark Atelier charts, large bars and boxes use steel blue. Lines keep the brighter blue. Heatmap boundaries follow the canvas color in either theme.
- Direct labels follow the final finite observation. They add no horizontal segments.
- Reference labels have opaque backgrounds on styled charts. The layout checks where numbers fall relative to each threshold.
- The advisor distinguishes histograms from bar charts. Copy feedback follows a successful clipboard write.
- Chart titles have more clearance. Control labels round for display, while calculations keep full precision. Integer error-bar positions use whole-number ticks unless you set your own locator.
- Plotly exports preserve legible whiskers, heatmap text contrast and room above waterfall steps.

See the [chart guide](guides/v080-preview.md) for examples and limitations.
