# 20 datasets · 150 chart scenarios

Benchmark manifests and outputs are generated with `benchmarks/run.py`. Data come from the public Seaborn example dataset repository at commit `71e2436a092d714350de0fc409ca8a8714e7e78f`. The repository describes these as sample datasets, some adapted from original sources. We do not redistribute their raw data or claim a common license for all underlying sources.

Datasets: anscombe, attention, car_crashes, diamonds, dots, dowjones, exercise, flights, fmri, geyser, glue, healthexp, iris, mpg, penguins, planets, seaice, taxis, tips, titanic.

Each dataset has seven distinct cases, plus ten additional cases covering orientation, log scale, grouped/faceted, step and filled distributions, ECDF, stacked traces, and area. Deterministic samples are used for dense scatter/strip/swarm; line cases aggregate actual observations by displayed x and sample at most 100 displayed coordinates. The benchmark records the full original row counts, URLs, and hashes. The 150 cases are figures, not 150 distinct chart types.

## Reproduce

```bash
pip install -e .
pip install scipy
python benchmarks/run.py --out chart-results
python benchmarks/gallery.py chart-results
```

For cloud static previews of Plotly, install Kaleido with Chrome available:
```bash
pip install kaleido
python benchmarks/run.py --out chart-results --plotly-images
```

The GitHub workflow `chart-benchmark.yml` runs this on a cloud runner, and publishes output PNGs, interactive HTML documents and run receipts as an Actions artifact. An internet connection is needed only for initial data retrieval and optional Plotly CDN HTML. Static PNGs do not depend on network access.

## Checks

- A renderer produces an actual raster figure, and labels stay within axes and do not overlap one another at the original or reduced size.
- Selected bar and scatter anchors match rendered artist geometry.
- ECDF & horizontal line labels use the correct metric; unsafe stacked area annotations are absent.
- Plotly figures serialize, maintain figure-wide label budgets, and preserve idempotence; the full-cloud run also exports PNG previews.
- Failures are retained as a result row (not silently skipped). Unsupported client-calculated marks are intentional, not failed rendering.

The first run on 0.1.0 produced 145/150 pass and five failed cases: histogram step, filled KDE both orientations, categorical scatter and unsafe area anchors. Follow-up semantic checks addressed ECDF horizontal/vertical plus horizontal line orientation. The improved version completed all 150 local cases (125 Matplotlib raster figures, 25 interactive Plotly HTML documents), with additional focused regression tests. Visual review also found equal-bar ranking, stacked histogram total height, and date precision issues; fixed with dedicated regression tests. Cloud Plotly previews also motivated compact scatter labels and per-panel budgets. Cloud compatibility, image rendering and public release are tracked separately.

## 0.1.2 adaptive-display QA

User-reported visual congestion was addressed in the scatter, faceted scatter and multi-boxplot cases. Focus mode selects two compact observed extrema and dims nonselected context without filtering rows; multi-box plots prioritize medians. Small bar charts retain their existing policy. The same 150 scenarios passed locally after the change, and 89 unit tests passed (including 18 focused adaptive regressions). The comparison image contains actual generated examples from the prior and candidate versions: [before/after](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/rendered/adaptive_comparison.png). The cloud benchmark is a separate release gate.
