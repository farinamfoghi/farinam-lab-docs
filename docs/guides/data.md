# Prepare the legacy wrapper examples

For the native API see the [Quickstart](../QUICKSTART.md). This setup imports the legacy Farinam notebook wrapper namespace, including its Seaborn-like functions.

All examples use deterministic synthetic business data, no network or private records. Install with `python -m pip install 'farinam-lab[all]'`. The all extra includes SciPy and statsmodels for the clustering and LOWESS examples. Run this cell once and then run any gallery cell independently.

```python
from farinam_lab.notebook import *
use(theme="light")
rng = np.random.default_rng(42)
regions = ["East", "North", "South", "West"]
df = pd.DataFrame({
    "order_id": [f"O{i:03}" for i in range(96)],
    "region": np.tile(regions, 24),
    "channel": np.repeat(["Online", "Retail"], 48),
    "segment": np.tile(["SMB", "Enterprise", "SMB"], 32),
    "visits": rng.integers(30, 180, 96),
    "price": rng.normal(60000, 8500, 96).round(2),
})
df["sales"] = (df["visits"] * .65 + rng.normal(12, 14, 96)
               + df["region"].map({"East": 15, "North": 7, "South": 0, "West": -5})).round(2)
df["margin"] = (df["sales"] * .25 + rng.normal(0, 3, 96)).round(2)
df.loc[0, "sales"] = 220
df.loc[1, "price"] = 110000
monthly = pd.DataFrame({
    "date": list(pd.date_range("2026-01-01", periods=10, freq="MS")) * 3,
    "channel": np.repeat(["Online", "Retail", "Partner"], 10),
    "sales": [33,42,49,46,61,64,70,78,83,87.396,
              38,44,52,55,59,68,72,80,85,87.2,
              29,34,41,43,48,55,60,67,73,81],
})
one = monthly.loc[monthly.channel == "Online"].copy()
summary = df.groupby("region", as_index=False).agg(sales=("sales", "sum"), visits=("visits", "sum"))
paired = pd.DataFrame({"region": regions, "before":[640,520,490,360], "after":[830,620,450,500]})
funnel = pd.DataFrame({"stage":["Visitors","Leads","Trials","Customers"],"count":[1000,420,160,52]})
corr = df[["visits","price","sales","margin"]].corr()
```
