"""Check an installed Farinam Lab release using synthetic grouped bars."""

import importlib.metadata
import os
import platform
import sys
import time

start = time.perf_counter()
import farinam_lab as fl

print("First import (ms)", round(1000 * (time.perf_counter() - start), 3))

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

assert fl.__version__ == importlib.metadata.version("farinam-lab")
if os.environ.get("EXPECTED_VERSION"):
    assert fl.__version__ == os.environ["EXPECTED_VERSION"]
print(platform.system(), platform.machine(), sys.version, fl.__version__)


def check_chart(count, horizontal):
    markets = [
        "North Coast", "Central Highlands West", "Lakeside", "South", "Western Valley",
        "Harbour", "Midtown", "Hills", "East Bay", "Bay View", "North Eastern District",
        "Valley", "Upper River", "North", "West", "Southern Islands", "East Valley",
    ]
    rows = []
    for period, offset in enumerate([0, 5, 9, 12]):
        for k in range(count):
            market = markets[(offset + k) % len(markets)]
            rows.append((str(2023 + period), market, 25 + k * 3 + period))
    frame = pd.DataFrame(rows, columns=["Year", "Market", "Amount"])
    x, y = ("Amount", "Year") if horizontal else ("Year", "Amount")
    ax = sns.barplot(data=frame, x=x, y=y, hue="Market", estimator="median", errorbar=None)
    fig = ax.fl.setup(top=count, sort="desc", preset="story", source="Example", interactive=True)
    visible = [trace for trace in fig.data if trace.showlegend]
    assert len(visible) == frame["Market"].nunique()
    assert sum(len(t.x) for t in fig.data) == len(frame)
    assert sum(sum(bool(label) for label in t.text) for t in fig.data) == len(frame)
    layout = fig.layout
    assert layout.legend.entrywidthmode == "fraction"
    source, = [a for a in layout.annotations if "Example" in a.text]
    assert source.yshift == 12 - layout.margin.b
    for canvas in [layout.width] if layout.width else [440, 610, 920]:
        width = canvas - layout.margin.l - layout.margin.r
        rows_used, used = 1, 0
        for trace in visible:
            span = trace.legendwidth * width + 5
            if used + span > width:
                rows_used += 1
                used = 0
            used += span
        plot_height = layout.height - layout.margin.b - layout.margin.t
        depth = 10 + 20 * rows_used + layout.legend.tracegroupgap * (rows_used - 1)
        gap = -source.yshift + layout.legend.y * plot_height - depth - source.font.size
        assert 6 <= gap <= 20
    if count == 7 and not horizontal:
        assert rows_used <= 6 and layout.margin.b < 280
    plt.close("all")
    print("Verified", count, "per year", x, y)


for n in (7, 10):
    for horizontal in (True, False):
        check_chart(n, horizontal)

# A narrow notebook needs room for each value above a separate column.
frame = pd.DataFrame(
    [(str(year), f"Market {k}", 5 + year % 10 + k) for year in range(2023, 2027) for k in range(12)],
    columns=["Year", "Market", "Amount"],
)
ax = sns.barplot(data=frame, x="Year", y="Amount", hue="Market", errorbar=None)
fig = ax.fl.setup(top=10, sort="asc", interactive=True)
xs = sorted(x for trace in fig.data for x in trace.x)
assert len(xs) == 40 and not fig.layout.autosize
pitch = min(b - a for a, b in zip(xs, xs[1:]))
width = fig.layout.width - fig.layout.margin.l - fig.layout.margin.r
left, right = fig.layout.xaxis.range
assert pitch * width / abs(right - left) >= 12
assert all(t.textangle == -90 and all(t.text) for t in fig.data)
print("Five grouped chart checks passed")
