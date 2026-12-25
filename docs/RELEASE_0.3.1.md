# Farinam Lab 0.3.1

Twelve targeted functional and visual fixes for existing native chart accessors. No plotting API migration is required.

- **Seaborn accessors:** JointGrid and ClusterGrid now expose the same lazy `.fl` accessor as FacetGrid and other Grid subclasses.
- **Categorical sorting:** unused pandas Categorical levels are omitted from sorted bar positions; observed values stay intact.
- **Grouped colors:** `bar_color` / `color` mappings recognize verified hue names as well as tick categories and mute unspecified series. Category names take precedence if both namespaces match.
- **Datetime markers:** string date targets match the converted native axis coordinates, including precise timestamps on either axis.
- **Figure-level composition:** native multi-axes Figures and Seaborn grids retain panel titles; the title, subtitle, and source are created once at figure level.
- **Shared legend rail:** `legend="shared"` reserves a bottom rail above the source and away from the title, including manually arranged native Seaborn grids.
- **Grid theme consistency:** an explicit `g.fl.setup(theme="dark")` or `theme="light"` applies the matching background, structural colors, ticks, legends and readable callouts across the figure, including independently configured panels and colorbars.
- **Line templates:** `{"North": "Peak {max}"}` labels only the actual North maximum; `{min}` labels only its minimum. Templates with `{value}` or `{y}` remain point-specific.
- **Reference pills:** line and shaded-span labels use a semi-opaque theme-paper pill with renderer-aware spacing.
- **Unique extrema:** explicit `x_marker` and `y_marker` selections replace automatic marks at the same rendered point when `show_marker="all"`, for Matplotlib/Seaborn and supported Plotly traces. Other points are unaffected.
- **Compact bar callouts:** renderer-time placement prefers short offsets just outside the bar tip, considers horizontal/vertical reference lines and uses nearby alternatives before long leaders.
- **Paired differences:** grouped bars use at least 22% automatic metric-axis headroom; arrow-free Δ labels sit above pairs while extrema use collision-aware leaders. Explicit limits remain authoritative.

```python
import farinam_lab as fl
g = fl.grid(1, 2)
g(1).bar(["Electronics", "Clothing", "Toys"], [85500, 75000, 29770])
g(1).fl.setup(unit="$", y_marker={"max": "green", "min": "red"},
              horiz_line={"Target": 65000})
g(2).plot([1, 2, 3, 4], [32, 55, 47, 85.5])
g(2).fl.setup(y_marker={"max": "green", "min": "red"})
g.fl.setup(title="Sales overview", theme="dark")
```

![Dark grid with unique extrema and local callouts](assets/native/visual-polish-031-dark.png)

![Light grid with the same rendered observations](assets/native/visual-polish-031-light.png)

## Additional audit charts

![Grouped bars, categorical sorting, date markers and reference spans (light)](assets/native/adversarial-031-light.png)

![Grouped bars, categorical sorting, date markers and reference spans (dark)](assets/native/adversarial-031-dark.png)

![Native facet grid with shared legend (light)](assets/native/adversarial-facet-031-light.png)

![Native facet grid with shared legend (dark)](assets/native/adversarial-facet-031-dark.png)

![Joint grid with shared legend (light)](assets/native/adversarial-joint-031-light.png)

![Joint grid with shared legend (dark)](assets/native/adversarial-joint-031-dark.png)

Reproduce the charts with `python examples/adversarial_031.py` and `python examples/visual_polish_031.py`. Regression coverage is in `tests/test_adversarial_031.py` and `tests/test_visual_polish_031.py`.

Collision-free placement is constrained by actual renderer space; very crowded charts can still need alternate offsets or fewer visible labels. Existing Plotly browser-side label placement is not a pixel-perfect Matplotlib renderer equivalent.

Upgrade with `pip install --upgrade farinam-lab`.
