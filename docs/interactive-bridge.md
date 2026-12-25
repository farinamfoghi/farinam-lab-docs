# Interactive native charts

The optional Plotly extra is required:

```bash
pip install 'farinam-lab[plotly]'
```

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import farinam_lab as fl

rng = np.random.default_rng(42)
df = pd.DataFrame({
    "region": np.repeat(["North", "South", "East", "West"], 30),
    "channel": np.tile(np.repeat(["Online", "Retail"], 15), 4),
    "revenue": np.round(rng.normal(np.repeat([62000, 43000, 55000, 72000], 30), 6500)),
})
df["id"] = [f"O-{i:03d}" for i in range(len(df))]
df.loc[0, "revenue"] = 110000

ax = sns.lineplot(data=df, x="region", y="revenue")
fig = ax.fl.setup(unit="$", interactive=True, title="auto")
fig  # rich display in Jupyter or Colab; use fig.show() in scripts
```

With the default `interactive=False`, setup returns the original native object.
To convert a chart that has already been styled without closing the native
figure, use `ax.fl.to_plotly()`. Set `close_mpl=True` to close it only after
successful conversion. The same methods apply to Matplotlib figures, Seaborn FacetGrid/JointGrid and
`fl.grid` grids. Native Plotly figures are returned unchanged by `to_plotly()`.

The bridge copies rendered geometry. It does not rerun Seaborn estimators,
re-bin histograms or invent source IDs. Histogram hover shows the actual bin
range. The pie converter exposes relative shares because original absolute
totals cannot be recovered from wedge geometry alone. Native bar centers and
baselines are retained so grouped and stacked geometry is not dodged twice.
Unsupported chart geometry (including 3D, polar and dendrogram axes) raises a
clear error. Styling and layout are translated where equivalent Plotly
features exist; browser rendering may differ from Matplotlib.




## Chart coverage

| Rendered chart | Plotly representation |
|---|---|
| Bar/count, grouped or stacked | Exact values, native centres, baselines, per-bar focus colors, value/share hover |
| Histogram (horizontal/vertical), step | Exact bins and interval hover or step-line geometry |
| Line, point, ECDF | Native vertices, colors, date and categorical axes, line shapes and direct-label rail |
| KDE, confidence bands | Filled envelopes, no re-estimation |
| Scatter, regression, strip, swarm | Exact offsets, optional regression/CI, WebGL above 3,000 points |
| Box | Precomputed five-number statistics; verified source IDs for matched fliers |
| Heatmap | Actual cells, mask, colormap, limits and cell text |
| Pie | Rendered relative shares and slice labels |

For a boxplot with known source rows, use `ax.fl.setup(data=df, id_col="id", interactive=True)`.
If source binding cannot be verified, no IDs are invented. Coincident verified
fliers can list multiple IDs. User-defined or unsupported geometries raise
`NotImplementedError`. Browser font availability and viewport affect annotation
spacing; precise pixel-for-pixel equivalence is not guaranteed. Plotly interactive
label reflow is not the Matplotlib collision manager.

## Categorical lines and performance

```python
# Preserve the actual categorical positions and rendered confidence band:
sns.lineplot(data=df, x="region", y="revenue").fl.setup(interactive=True)

# Explicitly hide the entire Plotly legend, including later trace additions:
sns.lineplot(data=df, x="region", y="revenue", hue="channel").fl.setup(
    interactive=True, legend="direct"
)
```

A categorical line with an empty CI collection (for pre-aggregated input) is
also a line, not a violin. Genuine violins remain unsupported by the bridge.
Large numeric scatter charts (>3,000 points) use WebGL; simple single-panel
scatter conversions without renderer-dependent labels skip the Matplotlib
raster pass while resolving scalar-mapped colors. Charts needing native
annotation placement or multi-panel layout still render normally. Heatmap
colorscales use a bounded, content-aware cache, including custom palettes.

## Version compatibility

```bash
# Version 4, with all static version 3 functionality retained:
python -m pip install -U "farinam-lab[plotly]"

# Exact previous release:
python -m pip install "farinam-lab==0.3.2"
```

Use separate virtual environments for simultaneous installations of different
versions because both export the same Python module, `farinam_lab`.
