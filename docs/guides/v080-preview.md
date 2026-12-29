# Farinam Lab 0.8 development preview

**Preview of 0.8.0rc4.** The current stable release on PyPI is 0.7.0. To run these examples you need 0.8.0rc4 or a compatible later version. You can explore all the charts in your browser without installing anything.

[Gallery](../chart-catalog-v080.html) · [Advisor demo](../hint-v080.html) · [Download the notebook](../downloads/v080.ipynb) · [Changes in rc4](../RELEASE_0.8.0rc4.md)

![Atelier in light mode](../images/v080/palette-atelier-light.png)

## Start once, then plot naturally

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import farinam_lab as fl

fl.setup()  # Atelier, light, auto-apply
df = pd.DataFrame({
    "category": ["Home", "Electronics", "Toys"] * 4,
    "region": ["East"] * 6 + ["West"] * 6,
    "revenue": [52000, 82000, 37000, 61000, 71000, 29000,
                51000, 68000, 33000, 46000, 85000, 42000],
})
```

With automatic notebook setup active, subsequent native charts inherit presentation settings at display time. Ordinary Seaborn code remains ordinary Seaborn code:

```python
ax = sns.barplot(data=df, x="category", y="revenue")
```

Use a chart-level override when necessary:

```python
ax.fl.setup(palette="consulting", unit="$", top=5,
            horiz_line={"Target": 65000}, source=None)
```

`auto=False` stores the options for explicit `.fl.setup()` calls without the notebook display hook. Explicit local values win. Local dictionaries merge with inherited dictionaries; unknown inherited focus categories are skipped, while explicitly mistyped categories raise an error. Explicit `None` clears an inherited parameter for that call. `inherit=False` ignores notebook accessor defaults; previously applied global Matplotlib rc settings may still affect the original chart. `fl.reset()` restores the session defaults and removes auto-apply hooks; `ax.fl.reset()` removes accessor-owned layers and restores the chart's native presentation. Legacy `fl.use()` retains its original non-auto behavior for legacy arguments.

## Palettes

Call `fl.palettes()` to inspect seven curated palettes: atelier (default), monocle, geneva, consulting, nordic, vivid and colorblind. The earlier preview name `editorial` remains accepted for compatibility. Use a hex list for a custom brand:

```python
fl.setup(palette=["#334155", "#0E7490", "#C08428", "#64748B"])
```

Curated palettes control categorical hues and heatmap color maps. Dark themes lift dark colors for readability. Explicit local focus colors take precedence. Existing continuous data encodings retain their original scalar values and norm. There is no theme mutation on import.

## Atelier default and context presets

```python
fl.setup()                # warm editorial paper
fl.setup(theme="dark")    # graphite and lifted mineral tones
fl.setup(preset="slide")  # warm-white background, larger type and 2.8 pt lines
fl.setup(preset="print")  # white background, grayscale tones, 300 dpi exports
```

Atelier uses the same fixed seven-color cycle, semantic colors, sequential/diverging heatmap ramps and neutral surfaces on every installation. It includes a short title rule, 18% base headroom on autoscaled bar/count/distribution axes, horizontal grid lines and a single bottom baseline. User axis limits, explicit heatmap maps and explicit focus colors take precedence. Matplotlib uses its bundled numeric font for tabular digits and the package's bundled heading font when using Atelier without a font override. Plotly uses the fixed colors and matching layout; browser fonts, rendering and responsive dimensions can differ. The exact visual output is not pixel-identical across operating systems or rendering engines.

## Custom palettes and private profiles

Atelier is the built-in portable default; the other listed palettes are optional. Define a rich palette locally using an ordinary dictionary. The following values are illustrative:

```python
custom = {
    "light_bg": "#F8FAFC", "dark_bg": "#1F2937",
    "ink": {"light": "#111827", "dark": "#F1F5F9"},
    "sub": {"light": "#475569", "dark": "#CBD5E1"},
    "grid": {"light": "#CBD5E1", "dark": "#475569"},
    "axis": "#64748B",
    "muted": "#CBD5E1", "dark_muted": "#64748B",
    "categorical": ["#0E7490", "#C2410C", "#64748B"],
    "dark_categorical": ["#67E8F9", "#FDBA74", "#CBD5E1"],
    "semantic": {"good": "#15803D", "bad": "#B91C1C",
                 "warn": "#B45309", "accent": "#0E7490"},
    "dark_semantic": {"accent": "#67E8F9"},
    "cmap_seq": ["#F8FAFC", "#0E7490"],
    "cmap_div": ["#B91C1C", "#F8FAFC", "#0E7490"],
    "accent_bar": "#C2410C",
}
fl.setup(palette=custom, theme="dark", accent_bar=True)
```

All keys are optional; missing keys inherit neutral defaults. The appearance colors and accent-rule color can be single colors or light/dark mappings. Dark categorical and semantic values override derived dark-mode colors. The accent rule is enabled by default for palette-based styling; disable it with `accent_bar=False` (or the boolean field in a local palette). A color-valued palette field specifies the rule color, not whether to show it. The rule has a 27-point width (36 CSS pixels at 96 dpi) and 2.8-point thickness. Horizontal reference labels are anchored away from the last bar and included in label collision layout.

Keep personal styling outside the project. Create `~/.farinam_lab.json` yourself with a plain JSON object of setup arguments, or a named profile mapping such as:

```json
{
  "profiles": {
    "personal": {
      "theme": "dark",
      "palette": ["#0E7490", "#C2410C", "#64748B"],
      "accent_bar": true
    }
  }
}
```

```python
fl.setup(profile="personal")
fl.setup(profile="/path/to/style.json", theme="light")
```

Set `FARINAM_LAB_PROFILE` to a profile name or JSON file path to load it when calling `fl.setup()`. Explicit options override profile defaults. `profile=None` bypasses the environment override for that call. Missing or invalid files raise an actionable exception without changing the existing session. No profile is loaded on import, bundled or transmitted. The package does not create, edit or overwrite the user's profile file. Retain the file locally and exclude it from version control.

## Comparing groups without crowded labels

![Sample sizes, median labels and outlier IDs](../images/v080/boxplot-ids.png)

```python
teams = pd.DataFrame({
    "team": ["East"] * 8 + ["West"] * 8,
    "sales": [20, 22, 23, 24, 26, 28, 29, 95, 31, 32, 32, 35, 38, 40, 41, 42],
})
ax = sns.boxplot(data=teams, x="team", y="sales")
ax.fl.setup(title="Sales distribution", data=teams, x="team", y="sales")
```

With two or more boxes, the default `show_marker="all"` keeps each median on its box. With a verified source, the category labels include sample counts and outliers can show their original IDs. Use `show_n=False` to omit the counts. To inspect the quartiles and whiskers on the chart, run `ax.fl.setup(show_marker="full")`. A single box already uses the detailed view. The complete statistics stay available through `ax.fl.report().summary`. In dense panels, inspect `ax.fl.outliers()` for records that do not fit as labels.

Dark Atelier uses `#3D73A8` for the first large surface and `#79B4EC` for the first line. Heatmaps use 1.5 pt canvas-colored boundaries. A direct series label stays beside its last finite observation, even if another series continues. On a bar chart, use `ax.fl.setup(horiz_line={"Target": 65, "Avg": "mean"})` to compare each bar with the target and the displayed mean. Styled reference labels have opaque backgrounds.

## Complete familiar charts

```python
fl.reset()
fl.setup()
sales = df.pivot_table(index="category", columns="region", values="revenue",
                       aggfunc="sum", fill_value=0)
ax = sales.plot.bar(stacked=True)
ax.fl.setup(pct=True, unit="$")
plt.show()

ax = df.groupby("category")["revenue"].sum().plot.pie()
ax.fl.setup(donut=True, min_pct=3)
plt.show()

g = sns.catplot(data=df, x="category", y="revenue", col="region", kind="bar")
g.fl.setup(title="auto", legend="shared", unit="$")

ax = sns.violinplot(data=df, x="category", y="revenue")
ax.fl.setup(stats=True, palette="nordic")
```

Stack labels show segment shares or values only for segments at least 8% of absolute stacked magnitude. Positive and negative stacks use separate signed totals. A donut center total is available only when Farinam Lab observed the actual pie inputs; the library never invents absolute sizes from angles. Multiple tiny slices may be grouped as Other. Plotly violin requires a verified named-column source and supports vertical/horizontal plots, grouped hues, split violins and supported facet grids. Unverified or mixed geometry is rejected rather than inventing observations. Boxen is translated into its rendered letter-value bands, not a misleading ordinary box. Different density engines can produce visually different violin contours. Standard confidence/area bands, steps and line error bars are converted from rendered geometry.

## Executive decisions

![Waterfall, funnel, bullet and control charts](../images/v080/executive-light.png)

```python
steps = pd.DataFrame({
    "stage": ["Opening", "Growth", "Costs", "Expansion"],
    "delta": [125, 40, -23, 18],
})
pipeline = pd.DataFrame({
    "stage": ["Leads", "Qualified", "Proposals", "Won"],
    "count": [125, 88, 45, 28],
    "target": [110, 95, 50, 35],
})
fl.waterfall(steps, x="stage", y="delta", unit="$")
fl.funnel(pipeline, stage="stage", value="count")
fl.bullet(pipeline, label="stage", actual="count", target="target",
          ranges=[40, 75, 125])
daily = pd.DataFrame({"day": range(1, 15),
                      "minutes": [22, 21, 20, 23, 21, 20, 36, 22, 21, 23, 20, 22, 21, 20]})
fl.control(daily, x="day", y="minutes", sigma=3)
```

The waterfall treats the first row as the opening value and all subsequent rows as signed changes; do not include a closing-total row. Funnel preserves stage order, calculates each rate using the previous stage and reports overall conversion. A step after zero has an undefined rate. Bullet requires positive targets, nonnegative actuals, and optional three increasing absolute band boundaries. Control uses sample standard deviation (`ddof=1`) and preserves the order provided; these are statistical control limits, not specifications or automatically valid evidence of a stable process.

All four accept `theme`, `palette`, `unit`, `source`, `title`, `ax` and `interactive`. Use `ax.fl.insights()` or `fig.fl.insights()` for the same structured executive facts.

```python
g = fl.grid("AB / CC")
fl.waterfall(steps, "stage", "delta", ax=g("A"))
fl.funnel(pipeline, "stage", "count", ax=g("B"))
fl.bullet(pipeline, "stage", "count", "target", ax=g("C"))
g.fl.to_plotly()
```

Control charts round only the displayed limit labels. Use `ax.fl.insights()` for the unrounded limits. Integer error-bar positions use whole-number ticks on an automatic linear x-axis. Explicit ticks and date axes keep their original scale.

## Visual advisor

```python
fl.hint()
fl.hint("dist")
fl.hint("waterfal")  # fuzzy matching
fl.hint(df)
fl.hint(df, x="category", y="revenue")
```

The local English advisor shows original SVG previews, use/avoid guidance, and code using the actual DataFrame column names. It inspects dtypes and a bounded sample; it does not mutate or transmit source data. It returns fewer than four recommendations when the requested combination does not justify more. Clipboard buttons require a frontend that permits HTML clipboard actions; the snippets remain selectable if a frontend strips them. A successful write changes the button to **Copied ✓**. If the browser denies clipboard access, select the code and copy it manually. Histogram previews use adjacent bins, while categorical bars have gaps.

## Interactive and release boundaries

Use `ax.fl.setup(interactive=True)` or `ax.fl.to_plotly()`. In notebook auto-conversion, the static figure closes to prevent double output. An already configured panel is not auto-processed again. A partly configured figure is not auto-converted as a whole. Arbitrary custom geometry, unverified or mixed violin geometry, arbitrary inset axes and unsupported Plotly types are not silently reconstructed.

This preview is tested locally on macOS ARM64/Python 3.13. Cross-platform wheels and the final public release require their own verification. The notebook uses synthetic data.
