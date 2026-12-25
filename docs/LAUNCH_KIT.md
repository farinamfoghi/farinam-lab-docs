# Launch kit — Farinam Lab

These drafts are ready for review and posting; no community posts have been submitted automatically. Use the actual gallery images and links, not mockups.

## GitHub release / PyPI

**Farinam Lab 0.4.2 — native charts, clearer documentation**

A documentation patch built on 0.4.1. The default stays native Matplotlib/Seaborn; interactive conversion is opt-in. The 0.4.1 fix preserves categorical lines and their rendered confidence bands, hides Plotly legends when explicitly disabled, uses WebGL for sufficiently large scatter charts, avoids an unnecessary raster pass in eligible conversions, and caches heatmap colorscales.

Start at https://github.com/farinamfoghi/farinam-lab and https://pypi.org/project/farinam-lab/. Install: `python -m pip install -U "farinam-lab[plotly,stats,rtl]"`.

## Reddit — r/Python

**I built a small accessor for native Seaborn and Matplotlib charts**

I spend a lot of time repeating chart labels, reference lines, and layout code in analysis notebooks. Farinam Lab adds a .fl accessor to native objects so I can plot normally and then enhance the result. It also has an opt-in Plotly bridge; it translates rendered data rather than rerunning the estimator.

The repository includes self-contained synthetic examples and explicit limitations. I would appreciate feedback on the API, particularly where automatic annotations become too crowded.

https://github.com/farinamfoghi/farinam-lab-docs

## Reddit — r/datascience

**How do you make exploratory charts explain themselves without extra boilerplate?**

I built Farinam Lab for my analytics notebooks: highlight actual values, add benchmarks, inspect verified boxplot outliers, and assemble a native grid. I wanted better evidence without replacing Pandas/Seaborn. I am interested in how others handle label density and source IDs, especially in dashboards with several panels.

Code and examples: https://github.com/farinamfoghi/farinam-lab-docs

## Show HN

**Show HN: Farinam Lab – chart-aware annotations for native Python plots**

Farinam Lab adds .fl.setup() to native charts, with compact analytical callouts, reference lines, source-aware boxplot reports, and optional Plotly conversion. It runs locally. It deliberately refuses unsupported interactive geometry rather than pretending it can translate all artists. The notebooks use synthetic data.

https://github.com/farinamfoghi/farinam-lab-docs

## LinkedIn carousel

1. **One plot, two presentations** — use hero_before_after.png.
2. **Make the actual values visible** — use the bar/line panels from gallery_overview.png.
3. **Explore distributions and verify outliers** — use the box/histogram panels.
4. **Build a dashboard with native charts** — use mosaic_dark_dashboard.png.
5. **Keep the same workflow; add interactivity when needed** — use interactive_bridge_preview.png; link to live Colab.

Caption: I built Farinam Lab because my data analysis notebooks kept repeating the same styling, annotation and reporting tasks. The library adds a native chart accessor instead of requiring a new plotting workflow. The latest guides include a Persian quickstart and executable examples. I'd value practical feedback on charts that still need manual work. https://github.com/farinamfoghi/farinam-lab-docs

## Newsletter pitch

Subject: A native Python chart accessor for analytical context

Farinam Lab is an open-source Python library for analysts using Seaborn, Matplotlib, Pandas and Plotly. It annotates actual rendered values, adds benchmark lines and date spans, verifies outlier IDs when source data is available, and composes native chart grids. The opt-in interactive bridge preserves supported rendered geometry; large numeric scatter plots use WebGL. It includes a reproducible cookbook and Colab notebooks rather than relying on external datasets.

Project: https://github.com/farinamfoghi/farinam-lab-docs
