# Farinam Lab 0.4.1

Patch release of the opt-in interactive bridge; the static default is unchanged.

- Fixed categorical Seaborn line plots, including default confidence bands,
  pre-aggregated values and empty CI collections. Categorical y-axis bands are
  converted in the correct direction too. Genuine violins remain unsupported.
- Explicit `legend="direct"` or `legend=False` disables the figure legend,
  even after more traces are added. Shared legends remain supported.
- Large, simple numeric scatter charts skip an unnecessary Matplotlib canvas
  raster pass before WebGL conversion; colors mapped from numeric data are
  resolved first. Renderer-dependent annotations and grid geometry retain
  their normal draw path.
- Heatmap colorscale sampling/encoding uses a bounded content-aware LRU cache,
  with no stale results due to identical custom colormap names or modification.
- Added regression coverage and light/dark categorical-line gallery examples.

Historical note: previous releases were installable at the time. For new installations, use the current release. See [interactive guide](interactive-bridge.md).
