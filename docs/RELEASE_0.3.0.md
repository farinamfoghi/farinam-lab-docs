# 0.3.0

- Native `.fl.setup()`, `.fl.reset()`, `.fl.save()`, `.fl.insights()`, and `.fl.report()` on original plot objects.
- One-based `fl.grid` for native Axes, named mosaics, shared legends, figure headings and hidden unused panels.
- Automatic metric-aware labels, verified source box details, local light/dark styling and typography, optional installed-font override.
- Existing 0.2.1 wrappers, helpers and regression fixes remain compatible.

See the [native gallery](guides/native-gallery.md) and [complete native reference](reference/native-accessor.md), including limits for client-rendered Plotly statistics and unavailable source information. Font discovery is lazy. Farinam Sans (Inter-derived OFL subset, Regular and Bold) is bundled for consistent offline typography; installed Inter takes precedence. Plotly also supports native correlation/group tests, paired bar/box differences, and explicit coordinate markers, using verified trace arrays.
