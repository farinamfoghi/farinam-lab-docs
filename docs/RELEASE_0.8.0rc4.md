# 0.8.0rc4 visual changes

This page previews 0.8.0rc4. The current PyPI release is 0.7.0.

- Grouped boxplots show medians and verified outlier IDs by default. Category ticks show valid sample counts when the source is verified. Request `show_marker="full"` for all five summary statistics. A single box keeps the detailed labels.
- On dark Atelier charts, large bars and boxes use steel blue. Lines keep the brighter blue. Heatmap boundaries follow the canvas color in either theme.
- Direct labels follow the final finite observation. They add no horizontal segments.
- Reference labels have opaque backgrounds on styled charts. The layout checks where numbers fall relative to each threshold.
- The advisor distinguishes histograms from bar charts. Copy feedback follows a successful clipboard write.
- Chart titles have more clearance. Control labels round for display, while calculations keep full precision. Integer error-bar positions use whole-number ticks unless you set your own locator.
- Plotly exports preserve legible whiskers, heatmap text contrast and room above waterfall steps.

See the [candidate guide](guides/v080-preview.md) for examples and the scope of local verification.
