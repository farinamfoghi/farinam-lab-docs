# Farinam Lab 0.4.0

## Semantic interactive bridge

- Native `ax.fl.setup(..., interactive=True)` styles first and returns a Plotly figure, closing the Matplotlib figure only after conversion succeeds.
- `ax.fl.to_plotly(close_mpl=False)` converts an existing native figure without replaying source data. Also works on supported Figure, FacetGrid, JointGrid and `fl.grid` layouts.
- Exact native geometry for bar/count, histogram, line/point/ECDF, density, scatter/regression/strip/swarm, precomputed boxes and heatmaps; pie relative shares.
- Theme, colors, data-aware hover, references, annotations and verified box outlier IDs.
- Date-string coordinates in native notes are converted using the axis units.

## Compatibility

The default `interactive=False` preserves the previous static workflow and original return types.
At the time of this historical release, 0.3.2 was available on PyPI. Use the current release for new installations. Plotly stays optional and lazily loaded.

## Limits

No original pie totals, raw estimates, or unverified source IDs are invented.
3D, polar, dendrogram, non-rectangular/custom and other unsupported geometries raise clear errors.
Browser rendering is not a pixel-identical clone of Matplotlib; annotation reflow during zoom is not guaranteed.

See [the bridge guide](interactive-bridge.md) and [the runnable interactive notebook](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/interactive_demo.ipynb).
