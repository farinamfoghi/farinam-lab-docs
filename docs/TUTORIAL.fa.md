# آموزش تصویری قدم‌به‌قدم Farinam Lab

> **نسخهٔ ۰٫۷٫۰:** [آموزش عملی نسخهٔ ۰٫۷٫۰](guides/analysis-workflows.fa.md)؛ همبستگی، Top/Bottom، انتخاب Hue و رجیستری داده‌های پرت بدون Widget.


با نمودار عادی شروع کن، هر بار یک تغییر بده و تفاوت را در تصویر واقعی ببین. اول فقط ۲۸ تصویر اصلی را دنبال کن؛ برای دیدن همهٔ مدل‌ها بخش‌های بازشدنی را باز کن. این مثال‌ها با نسخهٔ 0.4.2 اجرا شده‌اند.

**نصب:** در ترمینال `python -m pip install -U "farinam-lab[plotly,stats,rtl]"` را اجرا کن. در نوت‌بوک می‌توانی از `%pip` استفاده کنی و بعد کرنل را Restart کنی. هر مثال را در سلول جدا اجرا کن؛ اگر در یک اسکریپت هستی، بعد از هر نمودار `plt.show()` و `plt.close()` بزن. setup مجدد تنظیم‌های قبلی accessor را جایگزین می‌کند؛ برای ترکیب چند گزینه همه را در همان فراخوانی بنویس.

[English](TUTORIAL.md) · [API](API.md)

در هر مقایسه BEFORE یعنی قبل از همین تغییر و AFTER یعنی بعد از آن. متن‌ها و مقدارها از خروجی واقعی گرفته شده‌اند.

## 1. چرا Farinam Lab؟ مقایسه در ده ثانیه

### یک‌بار اجرا کن: دادهٔ تمرینی

همهٔ مثال‌ها روی همین سفارش‌های ساختگی هستند. این سلول را یک‌بار اجرا کن؛ تصویر پنج ردیف اول را نشان می‌دهد.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import farinam_lab as fl

rng = np.random.default_rng(42)
categories = ["Home", "Electronics", "Toys", "Clothing"]
df = pd.DataFrame({
    "category": np.repeat(categories, 30),
    "revenue": np.round(rng.normal(np.repeat([61000, 80000, 30000, 48000], 30), 4200)),
    "order_id": [f"ORD-{i:03d}" for i in range(120)],
})
df.loc[30, "revenue"] = 136000
df["visits"] = (df["revenue"] / 900 + rng.normal(0, 9, len(df))).round(1)
pair = pd.DataFrame({"category": categories, "2025": [54000, 70000, 32000, 45000],
                     "2026": [61000, 82600, 30000, 49000]})
grouped = pair.melt("category", var_name="year", value_name="revenue")
dates = pd.date_range("2026-01-01", periods=12, freq="MS")
trend = pd.DataFrame({"date": np.tile(dates, 2),
    "region": np.repeat(["North", "South"], 12),
    "sales_k": np.r_[[48, 51, 56, 53, 60, 65, 69, 67, 74, 79, 81, 87],
                    [32, 34, 36, 39, 38, 42, 44, 46, 45, 50, 54, 57]]})
ab = df[df["category"].isin(["Electronics", "Home"])].copy()
corr = df[["revenue", "visits"]].assign(cost=df["revenue"]*.7 + rng.normal(0, 5000, len(df))).corr()
s = df.groupby("category")["revenue"].mean()
df.head()
```

![یک‌بار اجرا کن: دادهٔ تمرینی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/00_sample_data.png)

### قدم صفر · سیبرن معمولی

ستون‌ها درست‌اند؛ ولی عددها روی نمودار نیستند و محور خوانایی کمتری دارد. از همین‌جا شروع می‌کنیم.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![قدم صفر · سیبرن معمولی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/01_raw_seaborn.png)

<details markdown="1">
<summary>کد کامل مت‌پلات‌لیب دستی را ببین</summary>


### راه دستی (۴۵ خط)

این کد واقعاً یک نسخهٔ دستی برای همین چهار ستون می‌سازد: مرتب‌سازی، رنگ، واحد پول، میانگین، فونت و فاصلهٔ برچسب‌ها. برای داده‌های دیگر احتمالاً باید فاصله‌ها را دوباره تنظیم کنی.

```python
from matplotlib.ticker import FuncFormatter
means = df.groupby("category")["revenue"].mean()
means = means.sort_values(ascending=False)
fig, ax = plt.subplots(figsize=(8, 4.5))
colors = ["#237c64"] + ["#8996a1"] * (len(means) - 1)
bars = ax.bar(means.index, means.values, color=colors, width=.72)
fig.set_facecolor("#ffffff")
ax.set_facecolor("#ffffff")
ax.set_axisbelow(True)
ax.grid(axis="y", color="#e2e8ee", linewidth=.7)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_color("#aab7c4")
ax.spines["bottom"].set_color("#aab7c4")
ax.spines["left"].set_linewidth(.8)
ax.spines["bottom"].set_linewidth(.8)
ax.tick_params(axis="both", colors="#536576", labelsize=10, length=0)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"${v/1000:,.0f}K"))
ax.set_ylim(0, means.max() * 1.24)
ax.set_xlabel("Category", fontsize=11, color="#142637")
ax.set_ylabel("Revenue", fontsize=11, color="#142637")
ax.set_title("Mean revenue by category", loc="left",
             fontsize=15, fontweight="bold", color="#142637", pad=18)
mean = means.mean()
ax.axhline(mean, color="#a74422", linestyle="--", linewidth=1)
ax.annotate(f"Mean: ${mean/1000:.1f}K", (.98, mean),
            xycoords=ax.get_yaxis_transform(), xytext=(-3, 5),
            textcoords="offset points", ha="right", fontsize=9,
            color="#a74422", bbox=dict(fc="white", ec="none", pad=2))
for tick in ax.get_xticklabels():
    tick.set_rotation(25)
    tick.set_ha("right")
for bar in bars:
    value = bar.get_height()
    center = bar.get_x() + bar.get_width() / 2
    # This offset is hand-tuned for these four bars.
    offset = 13 if abs(value-mean) < 4000 else 5
    ax.annotate(f"${value/1000:.1f}K", (center, value),
                xytext=(0, offset), textcoords="offset points",
                ha="center", va="bottom", color="#142637", fontsize=9)
fig.text(.1, .02, "Illustrative data", color="#536576", fontsize=9)
fig.subplots_adjust(left=.14, right=.95, top=.86, bottom=.22)
fig.canvas.draw()
# Inspect this specific image and adjust offsets again if labels collide.
# Unlike an automatic layout engine, these fixed offsets are not general.
fig
```

![راه دستی (۴۵ خط)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/01_manual_matplotlib.png)

</details>

### قدم یک · یک خط، بدون پارامتر

حالا فقط یک خط اضافه کن. فاصله‌ها، تایپوگرافی، محور و برچسب‌ها بهتر می‌شوند. فونت مناسب محیط خودکار انتخاب می‌شود؛ Farinam Sans هم همراه بسته است. واحد پول، مرتب‌سازی و میانگین را بعداً اضافه می‌کنیم.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![قدم یک · یک خط، بدون پارامتر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/02_zero_arg_magic.png)

## 2. رنگ‌ها

### یک رنگ

همهٔ ستون‌ها فیروزه‌ای می‌شوند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="teal")
```

![یک رنگ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/03_color_single.png)

### فقط چند دسته را برجسته کن

نام دقیق دسته‌ها را بنویس. بقیه کم‌رنگ می‌شوند؛ حذف نمی‌شوند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color={"Electronics": "green", "Toys": "red"})
```

![فقط چند دسته را برجسته کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/04_color_dict.png)

**رنگ‌های آماده:** `red`, `green`, `blue`, `orange`, `purple`, `teal`, `gold`, `pink`, `grey` (alias `gray`), `good` / `up`, `bad` / `down`, `warn`, plus `#HEX` and valid Matplotlib color strings.

<details markdown="1">
<summary>تمام حالت‌های دیگر رنگ و پالت</summary>


### فهرست رنگ‌ها

رنگ‌ها به‌ترتیب روی دسته‌ها اعمال می‌شوند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color=["teal", "gold", "purple", "pink"])
```

![فهرست رنگ‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_list.png)

### رنگ HEX دلخواه

از رنگ برند خودت استفاده کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="#4667A5")
```

![رنگ HEX دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_hex.png)

### رنگ عمومی

وقتی رنگ مخصوص یک نوع نمودار لازم نداری، color کافی است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color="green")
```

![رنگ عمومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic.png)

### نام پالت

پالت نام‌دار چند رنگ هماهنگ می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(palette="Set2")
```

![نام پالت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_palette.png)

### پالت دستی

لیست رنگ‌های خودت هم می‌تواند پالت باشد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(palette=["teal", "gold", "purple", "pink"])
```

![پالت دستی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/palette_list.png)

### شفافیت

صفر کاملاً شفاف و یک کاملاً پررنگ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(alpha=.45)
```

![شفافیت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_alpha.png)

### ستون گروهی: رنگ بر اساس سال

کلیدهای دیکشنری اینجا مقدارهای ستون year هستند، نه نام کالا.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
ax.fl.setup(bar_color={"2025": "grey", "2026": "green"})
```

![ستون گروهی: رنگ بر اساس سال](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_hue_only.png)

</details>

### اختلاف سال‌ها را هم نشان بده

فقط diff=True اضافه شده. مقدار Electronics از ۷۰٬۰۰۰ به ۸۲٬۶۰۰ رسیده؛ یعنی ۱۸٪ رشد. اختلاف بر اساس مقدارهای رسم‌شده است.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
ax.fl.setup(bar_color={"2025": "grey", "2026": "green"}, diff=True)
```

![اختلاف سال‌ها را هم نشان بده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/05_color_hue.png)

<details markdown="1">
<summary>تمام حالت‌های دیگر رنگ و پالت</summary>


### لیست رنگ عمومی

برای هر دسته یک رنگ بده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color=["teal","gold","purple","pink"])
```

![لیست رنگ عمومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic_list.png)

### دیکشنری رنگ عمومی

دسته‌های مورد نظر را با نام انتخاب کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(color={"Electronics":"green","Toys":"red"})
```

![دیکشنری رنگ عمومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/color_generic_dict.png)

</details>

## 3. مارکرهای هوشمند

### همهٔ برچسب‌های خودکار را بردار

False برچسب‌ها را حذف می‌کند؛ داده دست نمی‌خورد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=False)
```

![همهٔ برچسب‌های خودکار را بردار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/06_marker_none.png)

### فقط این دسته‌ها برچسب داشته باشند

نام دقیق دسته‌ها را در لیست بنویس.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=["Electronics", "Toys"])
```

![فقط این دسته‌ها برچسب داشته باشند](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/07_marker_list.png)

### متن برچسب را خودت بساز

آکولادها داخل رشتهٔ معمولی‌اند، نه f-string. درصد سهم از مجموع ستون‌های رسم‌شده است، نه از ردیف‌های خام.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics": "Top: {value} ({pct})", "Toys": "Low: {value}"})
```

![متن برچسب را خودت بساز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/08_marker_template.png)

**راهنمای آکولادها:** فقط از فیلدهای قابل‌تأیید نوع نمودار استفاده کن؛ فیلد ناموجود خطا می‌دهد.

| الگو | معنی | مثال نوع نمودار |
|---|---|---|
| `{name}` | نام گروه | bar, box, line |
| `{value}` | مقدار همان نقطه | bar, box, line |
| `{max} / {min}` | بیشترین / کمترین گروه رسم‌شده | bar, line, point |
| `{mean} / {median}` | میانگین / میانهٔ مقادیر رسم‌شدهٔ گروه | bar, line, point |
| `{pct}` | سهم از مجموع ستون‌های نامنفی | bar, count |
| `{delta}` | تغییر مقدار از ابتدا تا انتهای سری | line, point |
| `{n}` | تعداد نقاط رسم‌شده، نه الزاماً تعداد ردیف خام | line, point, scatter |
| `{x} / {y}` | مختصات رسم‌شده؛ x دسته‌ای ممکن است عدد باشد | supported marks |

<details markdown="1">
<summary>همهٔ حالت‌های انتخاب مارکر، قالب‌ها و سقف برچسب</summary>


### همه به‌صورت صریح

همان حالت پیش‌فرض.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="all")
```

![همه به‌صورت صریح](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_all.png)

### حالت True

معادل all.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=True)
```

![حالت True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_true.png)

### رشتهٔ none

معادل False.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="none")
```

![رشتهٔ none](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_none_string.png)

### یک نام دسته

فقط همان دسته.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="Electronics")
```

![یک نام دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_name.png)

### بیشترین

بیشترین مقدار رسم‌شده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="max")
```

![بیشترین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_max.png)

### کمترین

کمترین مقدار رسم‌شده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="min")
```

![کمترین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_min.png)

### لیست کمینه و بیشینه

چند دلیل انتخاب را در لیست بنویس.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=["max", "min"])
```

![لیست کمینه و بیشینه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_extrema.png)

### دلیل value

برچسب‌هایی را انتخاب کن که دلیل آن‌ها Value است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker="value")
```

![دلیل value](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_value.png)

### تابع به‌عنوان متن

تابع یک دیکشنری از مقدارهای خام معتبر می‌گیرد؛ برخلاف الگوی رشته‌ای که متن قالب‌بندی‌شده می‌گیرد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics": lambda p: f"USD {p['value']:,.0f}"})
```

![تابع به‌عنوان متن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_callable.png)

### سقف تعداد برچسب

حداکثر دو برچسب خودکار قرار می‌گیرد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(max_labels=2)
```

![سقف تعداد برچسب](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget.png)

### سقف صفر

سقف صفر یعنی بدون برچسب خودکار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(max_labels=0)
```

![سقف صفر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget_zero.png)

### داده‌های پرت

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="outliers", data=ab, id_col="order_id")
```

![داده‌های پرت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_outliers.png)

### میانه

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="median", data=ab, id_col="order_id")
```

![میانه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_median.png)

### چارک اول

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="q1", data=ab, id_col="order_id")
```

![چارک اول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_q1.png)

### چارک سوم

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="q3", data=ab, id_col="order_id")
```

![چارک سوم](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_q3.png)

### سبیل پایین

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="lower whisker", data=ab, id_col="order_id")
```

![سبیل پایین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_lower_whisker.png)

### سبیل بالا

فقط همین علامت باکس‌پلات را انتخاب کن؛ شناسهٔ پرت به دادهٔ معتبر نیاز دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(show_marker="upper whisker", data=ab, id_col="order_id")
```

![سبیل بالا](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_upper_whisker.png)

### بازهٔ پرتکرار

Peak برای نمودار توزیع معنی دارد.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(show_marker="peak")
```

![بازهٔ پرتکرار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_peak.png)

### نقطهٔ شروع

یکی از دو سر خط برچسب می‌گیرد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(show_marker="start")
```

![نقطهٔ شروع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_start.png)

### نقطهٔ پایان

یکی از دو سر خط برچسب می‌گیرد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(show_marker="end")
```

![نقطهٔ پایان](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_end.png)

### الگوی متن روی خط

الگوی فقط {max} روی نقطهٔ بیشینه می‌نشیند. delta و n از نقاط رسم‌شده به دست می‌آیند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North": "Peak {max}, Δ {delta}, n={n}"})
```

![الگوی متن روی خط](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_line_template.png)

</details>

### بیشترین و کمترین را رنگی کن

برچسب صریح جای برچسب خودکار همان نقطه را می‌گیرد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker={"max": "green", "min": "red"})
```

![بیشترین و کمترین را رنگی کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/09_ymarker_dict.png)

<details markdown="1">
<summary>همهٔ فرم‌های ورودی x_marker و y_marker</summary>


### مارکر Y: یک دلیل

یک بیشینهٔ محور Y را انتخاب کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker="max")
```

![مارکر Y: یک دلیل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_scalar.png)

### مارکر Y: لیست

دو نقطه را انتخاب کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_marker=["min", "max"])
```

![مارکر Y: لیست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_list.png)

### مارکر X: نام دسته

با نام دسته روی محور X تطبیق می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker="Toys")
```

![مارکر X: نام دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_name.png)

### مارکر X: لیست

دو نام دسته را انتخاب کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker=["Home", "Toys"])
```

![مارکر X: لیست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_list.png)

### مارکر X: دیکشنری

به هر نقطه رنگ جدا بده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker={"Toys": "red", "Electronics": "good"})
```

![مارکر X: دیکشنری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_dict.png)

### مارکر X: مختصات عددی

در محور دسته‌ای مت‌پلات‌لیب تیک دوم x=1 است؛ معمولاً نام دسته بهتر است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_marker=1)
```

![مارکر X: مختصات عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_coordinate.png)

### مارکر Y: عدد دقیق

مختصات Y واقعی را انتخاب کن، نه یک خط مرجع فرضی.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker=65)
```

![مارکر Y: عدد دقیق](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_number.png)

### مارکر X: تاریخ

رشتهٔ تاریخ با تاریخ واقعی روی خط تطبیق می‌دهد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker="2026-06-01")
```

![مارکر X: تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_date.png)

### مارکر X: لیست تاریخ

دو تاریخ را انتخاب کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker=["2026-06-01", "2026-10-01"])
```

![مارکر X: لیست تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_dates.png)

### مارکر X: دیکشنری تاریخ

نقطهٔ زمانی و رنگ آن را مشخص کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker={"2026-06-01": "purple"})
```

![مارکر X: دیکشنری تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_date_dict.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های انتخاب مارکر، قالب‌ها و سقف برچسب</summary>


### حالت مارکر: خودکار

تعیین کن برچسب‌های خط چقدر جزئیات داشته باشند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="auto")
```

![حالت مارکر: خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_auto.png)

### حالت مارکر: تمرکز

تعیین کن برچسب‌های خط چقدر جزئیات داشته باشند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="focus")
```

![حالت مارکر: تمرکز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_focus.png)

### حالت مارکر: جزئیات

تعیین کن برچسب‌های خط چقدر جزئیات داشته باشند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(marker_mode="detail")
```

![حالت مارکر: جزئیات](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_mode_detail.png)

### تاپل نام‌ها

تاپل هم مانند لیست نام‌ها عمل می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker=("Electronics","Toys"))
```

![تاپل نام‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_tuple.png)

### نام و مقدار همان نقطه

نام دسته و مقدار واقعی همان نقطه را نشان بده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics":"{name}: {value}"})
```

![نام و مقدار همان نقطه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_name.png)

### کمینه در الگوی متن

الگوی شامل کمینه فقط نقطهٔ کمینه را انتخاب می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Low: {min}"})
```

![کمینه در الگوی متن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_min.png)

### میانگین سری

برچسب روی بیشینه است؛ میانگین، مقدار سری رسم‌شده را توصیف می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Peak {max}; avg {mean}"})
```

![میانگین سری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_mean.png)

### میانهٔ سری

برچسب روی کمینه است؛ میانه، مقدار سری را توصیف می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(show_marker={"North":"Low {min}; median {median}"})
```

![میانهٔ سری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_median.png)

### مختصات رسم‌شده

مختصات X ستون دسته‌ای همان موقعیت تیک است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(show_marker={"Electronics":"x={x}, y={y}"})
```

![مختصات رسم‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_template_xy.png)

</details>

<details markdown="1">
<summary>همهٔ فرم‌های ورودی x_marker و y_marker</summary>


### دو انتهای محور X

زودترین و دیرترین مختصات رسم‌شدهٔ X را انتخاب کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker=["min","max"])
```

![دو انتهای محور X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_extrema.png)

### بیشترین X

آخرین تاریخ را انتخاب کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(x_marker="max")
```

![بیشترین X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xmarker_max.png)

### لیست عددی Y

مقدارهای واقعاً رسم‌شده را انتخاب کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker=[48,87])
```

![لیست عددی Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_numeric_list.png)

### دیکشنری عددی Y

به مختصات انتخاب‌شده رنگ جدا بده.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_marker={48:"red",87:"green"})
```

![دیکشنری عددی Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_numeric_dict.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های انتخاب مارکر، قالب‌ها و سقف برچسب</summary>


### سقف خودکار مارکر

None سقف پیش‌فرض پریست را استفاده می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(max_labels=None)
```

![سقف خودکار مارکر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/marker_budget_auto.png)

</details>

<details markdown="1">
<summary>همهٔ فرم‌های ورودی x_marker و y_marker</summary>


### نام دسته روی محور Y

در نمودار افقی، دسته روی Y است.

```python
ax = sns.barplot(data=df, y="category", x="revenue", errorbar=None)
ax.fl.setup(y_marker="Toys")
```

![نام دسته روی محور Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ymarker_horizontal_name.png)

</details>

## 4. خط مرجع، بازه و یادداشت

### میانگین را روی نمودار نشان بده

میانگین مقدارهای همین ستون‌ها محاسبه می‌شود. در تصویر قبل، واحد پول از قبل تنظیم شده است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$", horiz_line="mean")
```

![میانگین را روی نمودار نشان بده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/10_ref_mean.png)

### چند خط مرجع با نام

یک هدف ثابت و یک میانگین محاسبه‌شده با همان واحد دلار اضافه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$", horiz_line={"Target": 65000, "Avg": "mean"})
```

![چند خط مرجع با نام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/11_ref_dict.png)

### یک محدوده را رنگی کن

تاپل دوتایی یک بازه است؛ لیست دو عدد، دو خط جداست.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line={"Normal Range": (40000, 65000)})
```

![یک محدوده را رنگی کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/12_ref_hspan.png)

### تاریخ رویداد و بازهٔ کمپین

دیکشنری شامل یک تاریخ و یک تاپل تاریخ است. رشتهٔ تاریخ روی محور زمانی تبدیل می‌شود.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line={"Launch": "2026-06-01", "Promo": ("2026-08-01", "2026-10-01")})
```

![تاریخ رویداد و بازهٔ کمپین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/13_ref_date_span.png)

### به یک اتفاق اشاره کن

مختصات یادداشت (تاریخ، مقدار) است؛ مقدارهای این خط برحسب هزار هستند.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(note={"Campaign started": ("2026-06-01", 65)})
```

![به یک اتفاق اشاره کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/14_note.png)

<details markdown="1">
<summary>همهٔ شکل‌های ورودی خط مرجع و یادداشت</summary>


### یک عدد ثابت

یک حد ثابت.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=65000)
```

![یک عدد ثابت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_number.png)

### میانه

میانهٔ مقدارهای رسم‌شده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line="median")
```

![میانه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_median.png)

### چند خط با لیست

دو خط جدا.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=[40000, 65000])
```

![چند خط با لیست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_list.png)

### بازهٔ بدون نام

یک ناحیهٔ رنگی بدون نام سفارشی.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(horiz_line=(40000, 65000))
```

![بازهٔ بدون نام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_tuple.png)

### یادداشت ساده

یک یادداشت کوتاه داخل نمودار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(note="Excludes refunds")
```

![یادداشت ساده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_notestring.png)

### خط عمودی عددی

خط عددی روی محور داده.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=65000)
```

![خط عمودی عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_number.png)

### میانگین عمودی

میانگین داده‌های اصلیِ توزیع.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line="mean", data=df)
```

![میانگین عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_mean.png)

### میانهٔ عمودی

میانه روی محور داده.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line="median", data=df)
```

![میانهٔ عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_median.png)

### لیست خطوط عمودی

دو خط عمودی جدا.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=[40000, 65000])
```

![لیست خطوط عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_list.png)

### بازهٔ عمودی

یک بازهٔ رنگی عمودی.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line=(40000, 65000))
```

![بازهٔ عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_tuple.png)

### خطوط عمودی نام‌دار

خط نام‌دار و میانهٔ معتبر.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(vert_line={"Target": 65000, "Median": "median"}, data=df)
```

![خطوط عمودی نام‌دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_vertical_dict.png)

### یک تاریخ

یک رویداد زمانی.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line="2026-06-01")
```

![یک تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date.png)

### لیست تاریخ

دو رویداد زمانی.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line=["2026-04-01", "2026-09-01"])
```

![لیست تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date_list.png)

### تاپل تاریخ

یک بازهٔ زمانی.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(vert_line=("2026-08-01", "2026-10-01"))
```

![تاپل تاریخ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ref_date_tuple.png)

</details>

## 5. عنوان، واحد، مقیاس، تم و فونت

### عنوان خودکار

عنوان بر اساس مقدارهای واقعی نمودار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto")
```

![عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_auto.png)

### واحد دلار اضافه کن

فقط واحد عوض شد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$")
```

![واحد دلار اضافه کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_unit.png)

### ستون‌ها را مرتب کن

همان ستون‌ها مرتب می‌شوند؛ محاسبهٔ جدیدی انجام نمی‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$", sort=True)
```

![ستون‌ها را مرتب کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/story_sort.png)

### در پایان منبع را بنویس

فقط source اضافه شده. سه قدم قبلی هر تنظیم دیگر را جدا آموزش دادند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", unit="$", sort=True, source="ERP 2026")
```

![در پایان منبع را بنویس](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/15_story_title_unit.png)

### محور مقدار را از صفر شروع کن

روی نمودار خطی، صفر باعث می‌شود دامنهٔ کامل‌تر را ببینی.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_lim="zero")
```

![محور مقدار را از صفر شروع کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/16_scales_limits.png)

### ظاهر تیره

زمینه، متن و علامت‌ها با تم تیره هماهنگ می‌شوند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="dark")
```

![ظاهر تیره](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/17_dark_mode.png)

### نمودار فارسی

با نصب افزونهٔ rtl، حروف خودکار شکل می‌گیرند. در نمونهٔ خام ممکن است حروف جدا باشند؛ تصویر بعد از قابلیت واقعی کتابخانه استفاده می‌کند.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", y_label="درآمد", rtl=True)
```

![نمودار فارسی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/18_persian_rtl.png)

<details markdown="1">
<summary>همهٔ حالت‌های عنوان، ترتیب و نمایش</summary>


### عنوان دلخواه

عنوان دلخواهت را بنویس.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="Mean revenue by category")
```

![عنوان دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_text.png)

### عنوان خودکار True

معادل auto.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title=True)
```

![عنوان خودکار True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_true.png)

### زیرعنوان دلخواه

یک توضیح کوتاه زیر عنوان.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(subtitle="Values are category means")
```

![زیرعنوان دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_text.png)

### زیرعنوان خودکار

خلاصه‌ای از خود نمودار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(subtitle=True)
```

![زیرعنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_auto.png)

### بدون زیرعنوان خودکار

عنوان خودکار بماند، زیرعنوان حذف شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="auto", subtitle=False)
```

![بدون زیرعنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/subtitle_off.png)

### نام محور افقی

فقط نام محور عوض می‌شود، نه ستون داده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(x_label="Product category")
```

![نام محور افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/xlabel.png)

### نام محور عمودی

نام محور عمودی را عوض کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(y_label="Average revenue")
```

![نام محور عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/ylabel.png)

### مرتب‌سازی صعودی

از کوچک به بزرگ.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort="asc")
```

![مرتب‌سازی صعودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_asc.png)

### مرتب‌سازی نزولی

از بزرگ به کوچک؛ همان True.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort="desc")
```

![مرتب‌سازی نزولی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_desc.png)

### ترتیب اصلی

ترتیب دست نمی‌خورد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(sort=False)
```

![ترتیب اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/sort_off.png)

### یک رقم اعشار

تعداد اعشار از صفر تا ۱۲ قابل تنظیم است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(decimals=1)
```

![یک رقم اعشار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/decimals.png)

### چرخش نام دسته‌ها

زاویه را به درجه وارد کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x=30)
```

![چرخش نام دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate.png)

### چرخش خودکار

براساس فضا تصمیم گرفته می‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x="auto")
```

![چرخش خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate_auto.png)

### حفظ چرخش اصلی

زاویهٔ اصلی دست نمی‌خورد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(rotate_x=None)
```

![حفظ چرخش اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rotate_none.png)

### انتخاب فونت نصب‌شده

این فونت همراه بسته است. نام خانوادهٔ نصب‌شده را دقیق وارد کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(font="Farinam Sans")
```

![انتخاب فونت نصب‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/font.png)

### اندازهٔ فونت

اندازهٔ مثبت قلم.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(font_size=12)
```

![اندازهٔ فونت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/font_size.png)

### سهم ستون‌ها

درصد سهم از مقدارهای مثبت رسم‌شده.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(pct=True)
```

![سهم ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/bar_pct.png)

### تعیین نوع نمودار

فقط اگر تشخیص نوع نمودار اشتباه بود، آن را صریح تعیین کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(kind="bar")
```

![تعیین نوع نمودار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/bar_kind.png)

</details>

<details markdown="1">
<summary>مقیاس، واحد، حدود و جهت محور</summary>


### خلاصه‌نویسی اعداد: "auto"

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact="auto")
```

![خلاصه‌نویسی اعداد: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_auto.png)

### خلاصه‌نویسی اعداد: True

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact=True)
```

![خلاصه‌نویسی اعداد: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_true.png)

### خلاصه‌نویسی اعداد: False

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(compact=False)
```

![خلاصه‌نویسی اعداد: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/compact_false.png)

### معکوس کردن X: True

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_x=True)
```

![معکوس کردن X: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_x_true.png)

### معکوس کردن X: False

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_x=False)
```

![معکوس کردن X: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_x_false.png)

### معکوس کردن Y: True

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_y=True)
```

![معکوس کردن Y: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_y_true.png)

### معکوس کردن Y: False

محور و نمایش مقدارها را مقایسه کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(invert_y=False)
```

![معکوس کردن Y: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/invert_y_false.png)

### واحد: دلار

واحد فقط شیوهٔ نمایش را عوض می‌کند؛ مقدار و مقیاس داده ثابت می‌ماند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
```

![واحد: دلار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_currency.png)

### واحد: درصد

واحد فقط شیوهٔ نمایش را عوض می‌کند؛ مقدار و مقیاس داده ثابت می‌ماند.

```python
ax = sns.barplot(x=["A", "B", "C"], y=[25, 50, 75], errorbar=None)
ax.fl.setup(unit="%")
```

![واحد: درصد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_percent.png)

### واحد: واحد وزن

واحد فقط شیوهٔ نمایش را عوض می‌کند؛ مقدار و مقیاس داده ثابت می‌ماند.

```python
ax = sns.barplot(x=["A", "B", "C"], y=[25, 50, 75], errorbar=None)
ax.fl.setup(unit="kg")
```

![واحد: واحد وزن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/unit_physical_unit.png)

### مقیاس X: linear

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="linear")
```

![مقیاس X: linear](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_linear.png)

### مقیاس X: log

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="log")
```

![مقیاس X: log](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_log.png)

### مقیاس X: symlog

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_scale="symlog")
```

![مقیاس X: symlog](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_scale_symlog.png)

### مقیاس Y: linear

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="linear")
```

![مقیاس Y: linear](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_linear.png)

### مقیاس Y: log

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="log")
```

![مقیاس Y: log](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_log.png)

### مقیاس Y: symlog

مقیاس log به مقدارهای مثبت نیاز دارد؛ symlog صفر و مقدار منفی را هم می‌پذیرد.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_scale="symlog")
```

![مقیاس Y: symlog](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_scale_symlog.png)

### حدود مشخص X

تاپل دوتایی حد پایین و بالای نمایش است؛ داده تغییر نمی‌کند.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_lim=(20, 170))
```

![حدود مشخص X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_lim_tuple.png)

### حدود مشخص Y

تاپل دوتایی حد پایین و بالای نمایش است؛ داده تغییر نمی‌کند.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup(y_lim=(20, 100))
```

![حدود مشخص Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_lim_tuple.png)

### صفر روی محور X

ابتدای محور عددی افقی را صفر کن.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_lim="zero")
```

![صفر روی محور X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_lim_zero.png)

### واحد مخصوص X

تعداد بازدید با مقدار درآمد یکی نیست.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(x_unit="visits")
```

![واحد مخصوص X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/x_unit.png)

### واحد مخصوص Y

فقط محور عمودی دلار می‌گیرد.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(y_unit="$")
```

![واحد مخصوص Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/y_unit.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های نام‌دار ظاهر و اندازه</summary>


### کادر محور: clean

حالت خطوط اطراف محور عوض می‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="clean")
```

![کادر محور: clean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_clean.png)

### کادر محور: all

حالت خطوط اطراف محور عوض می‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="all")
```

![کادر محور: all](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_all.png)

### کادر محور: none

حالت خطوط اطراف محور عوض می‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines="none")
```

![کادر محور: none](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_none.png)

### خطوط شبکه: "x"

جهت خطوط شبکه را انتخاب کن یا آن‌ها را بردار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="x")
```

![خطوط شبکه: "x"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_x.png)

### خطوط شبکه: "y"

جهت خطوط شبکه را انتخاب کن یا آن‌ها را بردار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="y")
```

![خطوط شبکه: "y"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_y.png)

### خطوط شبکه: "both"

جهت خطوط شبکه را انتخاب کن یا آن‌ها را بردار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid="both")
```

![خطوط شبکه: "both"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_both.png)

### خطوط شبکه: True

جهت خطوط شبکه را انتخاب کن یا آن‌ها را بردار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=True)
```

![خطوط شبکه: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_true.png)

### خطوط شبکه: False

جهت خطوط شبکه را انتخاب کن یا آن‌ها را بردار.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=False)
```

![خطوط شبکه: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_false.png)

### تم: auto

auto از محیط کمک می‌گیرد؛ light تم روشن را صریح انتخاب می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="auto")
```

![تم: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/theme_auto.png)

### تم: light

auto از محیط کمک می‌گیرد؛ light تم روشن را صریح انتخاب می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(theme="light")
```

![تم: light](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/theme_light.png)

### پریست: clean

حالت متعادل پیش‌فرض.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="clean")
```

![پریست: clean](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_clean.png)

### پریست: story

تمرکز و برچسب‌های کمتر.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="story")
```

![پریست: story](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_story.png)

### پریست: eda

بودجهٔ بیشتر برای برچسب‌ها.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="eda")
```

![پریست: eda](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_eda.png)

### پریست: paper

تایپ فشرده‌تر برای چاپ.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(preset="paper")
```

![پریست: paper](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/preset_paper.png)

### اندازه: "auto"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="auto")
```

![اندازه: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_auto.png)

### اندازه: None

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size=None)
```

![اندازه: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_none.png)

### اندازه: "small"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="small")
```

![اندازه: "small"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_small.png)

### اندازه: "medium"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="medium")
```

![اندازه: "medium"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_medium.png)

### اندازه: "wide"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="wide")
```

![اندازه: "wide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_wide.png)

### اندازه: "tall"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="tall")
```

![اندازه: "tall"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_tall.png)

### اندازه: "square"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="square")
```

![اندازه: "square"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_square.png)

### اندازه: "slide"

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size="slide")
```

![اندازه: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_slide.png)

### اندازه: (9, 5)

اندازه‌های نام‌دار نسبت ابعاد مشخص دارند؛ None اندازهٔ اصلی را حفظ می‌کند؛ تاپل برحسب اینچ است.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(size=(9, 5))
```

![اندازه: (9, 5)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/size_tuple.png)

### فارسی: "auto"

auto متن راست‌به‌چپ را تشخیص می‌دهد؛ False شکل‌دهی را خاموش می‌کند. افزونهٔ rtl را نصب کن.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", rtl="auto")
```

![فارسی: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rtl_auto.png)

### فارسی: False

auto متن راست‌به‌چپ را تشخیص می‌دهد؛ False شکل‌دهی را خاموش می‌کند. افزونهٔ rtl را نصب کن.

```python
fa = df.assign(category=df.category.map({"Home": "خانه", "Electronics": "دیجیتال",
    "Toys": "اسباب‌بازی", "Clothing": "پوشاک"}))
ax = sns.barplot(data=fa, x="category", y="revenue", errorbar=None)
ax.fl.setup(title="میانگین درآمد", rtl=False)
```

![فارسی: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/rtl_false.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های عنوان، ترتیب و نمایش</summary>


### عنوان خودکار جلسه را خاموش کن

اگر عنوان خودکار در جلسه فعال است، False آن را حذف می‌کند.

```python
fl.use(title="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(title=False)
```

![عنوان خودکار جلسه را خاموش کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/title_false.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های نام‌دار ظاهر و اندازه</summary>


### حفظ کادر اصلی

None کادر اصلی را حفظ می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(spines=None)
```

![حفظ کادر اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/spines_native.png)

### حفظ شبکهٔ اصلی

None تنظیم شبکهٔ اصلی را حفظ می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(grid=None)
```

![حفظ شبکهٔ اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_native.png)

</details>

## 6. انواع اصلی نمودار

### نام هر خط کنار خودش

نام سری کنار انتهای خط قرار می‌گیرد و راهنمای تکراری حذف می‌شود. تصویر قبل راهنمای عادی دارد.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="direct")
```

![نام هر خط کنار خودش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/19_lineplot_direct.png)

### باکس‌پلات را بخوان

سبیل‌ها، چارک‌ها، میانه و داده‌های پرت خودکار مشخص می‌شوند. در قدم‌های بعد دادهٔ خام را هم متصل می‌کنیم.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup()
```

![باکس‌پلات را بخوان](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/20_boxplot_full.png)

### هیستوگرام: دلار روی محور داده

خط میانه عمودی است و محور فراوانی همچنان تعداد را نشان می‌دهد. تصویر قبل عنوان و واحد دارد.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto", unit="$", vert_line="median", data=df)
```

![هیستوگرام: دلار روی محور داده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/21_histogram.png)

### آمار رگرسیون را اضافه کن

فقط stats اضافه شده. همبستگی به معنی علت و معلول نیست.

```python
ax = sns.regplot(data=df, x="visits", y="revenue")
ax.fl.setup(stats=True, x_unit="visits", y_unit="$")
```

![آمار رگرسیون را اضافه کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/22_regplot_stats.png)

### فقط یک نیمهٔ ماتریس همبستگی

مثلث بالایی تکراری است. رنگ متن بر اساس رنگ واقعی خانه انتخاب می‌شود.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
ax.fl.setup(mask_upper=True)
```

![فقط یک نیمهٔ ماتریس همبستگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/23_heatmap_mask.png)

### نمودار پانداس هم قابل استفاده است

نمودار مت‌پلات‌لیب پانداس هم یک Axes برمی‌گرداند و همان accessor را دارد.

```python
ax = s.plot(kind="bar")
ax.fl.setup(title="auto", unit="$")
```

![نمودار پانداس هم قابل استفاده است](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/24_pandas_mpl.png)

<details markdown="1">
<summary>همهٔ حالت‌های خط، تمرکز و راهنما</summary>


### یک رنگ خط

همهٔ خطوط رنگ یکسان می‌گیرند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color="teal")
```

![یک رنگ خط](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_single.png)

### لیست رنگ خط

رنگ‌ها به‌ترتیب سری‌ها اعمال می‌شوند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color=["blue", "orange"])
```

![لیست رنگ خط](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_list.png)

### یک خط برجسته

خط دیگر کم‌رنگ می‌شود.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(line_color={"North": "blue"})
```

![یک خط برجسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_color_dict.png)

### تمرکز روی یک گروه

نام واقعی سری را بنویس.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus="North")
```

![تمرکز روی یک گروه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_name.png)

### تمرکز روی چند گروه

چند نام واقعی را در لیست وارد کن.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus=["North", "South"])
```

![تمرکز روی چند گروه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_list.png)

### تمرکز همراه رنگ

نام‌ها را به رنگ‌ها وصل کن.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(focus={"North": "green", "South": "orange"})
```

![تمرکز همراه رنگ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/focus_mapping.png)

### درصد تغییر ابتدا تا انتها

خط North از قبل برجسته است؛ فقط pct_change اضافه می‌شود. تغییر از دو سر خط محاسبه می‌شود.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="direct", line_color={"North": "blue"}, pct_change=True)
```

![درصد تغییر ابتدا تا انتها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/line_pct_change.png)

### راهنمای نمودار: "auto"

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="auto")
```

![راهنمای نمودار: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_auto.png)

### راهنمای نمودار: True

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=True)
```

![راهنمای نمودار: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_true.png)

### راهنمای نمودار: False

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=False)
```

![راهنمای نمودار: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_false.png)

### راهنمای نمودار: None

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend=None)
```

![راهنمای نمودار: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_none.png)

### راهنمای نمودار: "top"

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="top")
```

![راهنمای نمودار: "top"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_top.png)

### راهنمای نمودار: "outside"

auto برای خطوط مناسب برچسب انتهایی می‌گذارد؛ None رفتار راهنمای اصلی را حفظ می‌کند.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(legend="outside")
```

![راهنمای نمودار: "outside"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legend_outside.png)

</details>

<details markdown="1">
<summary>همهٔ حالت‌های باکس، سبیل، تعداد و منبع</summary>


### دادهٔ اصلی را متصل کن

همان زیرمجموعه‌ای که رسم شده را بده. تطبیق با شکل باکس بررسی می‌شود.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab)
```

![دادهٔ اصلی را متصل کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_bind.png)

### شناسهٔ واقعی سفارش

فقط id_col اضافه شده. شناسهٔ پرت ORD-030 است، نه مختصات نمودار.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
```

![شناسهٔ واقعی سفارش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_id.png)

### مقایسهٔ آماری دو گروه

stats=True به SciPy و دادهٔ تأییدشده نیاز دارد. آزمون همین دو گروه را مقایسه می‌کند.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(stats=True, data=ab, id_col="order_id", unit="$")
```

![مقایسهٔ آماری دو گروه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_test.png)

### آمار باکس: "all"

all همهٔ نشانه‌های ساختاری، median میانه و پرت‌ها، و False حذف برچسب‌های باکس.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats="all")
```

![آمار باکس: "all"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_all.png)

### آمار باکس: "median"

all همهٔ نشانه‌های ساختاری، median میانه و پرت‌ها، و False حذف برچسب‌های باکس.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats="median")
```

![آمار باکس: "median"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_median.png)

### آمار باکس: False

all همهٔ نشانه‌های ساختاری، median میانه و پرت‌ها، و False حذف برچسب‌های باکس.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id", box_stats=False)
```

![آمار باکس: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_stats_false.png)

### تعداد مشاهدات: "auto"

تعداد از دادهٔ تأییدشده محاسبه می‌شود.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n="auto")
```

![تعداد مشاهدات: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_auto.png)

### تعداد مشاهدات: True

تعداد از دادهٔ تأییدشده محاسبه می‌شود.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n=True)
```

![تعداد مشاهدات: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_true.png)

### تعداد مشاهدات: False

تعداد از دادهٔ تأییدشده محاسبه می‌شود.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, show_n=False)
```

![تعداد مشاهدات: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/show_n_false.png)

### نام صریح ستون‌ها

دقیقاً همان ستون‌های رسم‌شده را معرفی کن؛ وقتی نام محور را تغییر داده‌ای مفید است.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, x="category", y="revenue", id_col="order_id")
```

![نام صریح ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_source_xy.png)

### قانون سبیل را مشخص کن

در رسم اصلی و accessor باید قانون یکسان باشد. اینجا هر دو صدک ۵ و ۹۵ هستند.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", whis=(5, 95), width=.52)
ax.fl.setup(data=ab, id_col="order_id", whis=(5, 95))
```

![قانون سبیل را مشخص کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_whis.png)

### سبیل با ضریب عددی

ضریب فاصلهٔ بین چارک‌ها را در هر دو فراخوانی یکسان قرار بده. پیش‌فرض ۱٫۵ است.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", whis=2, width=.52)
ax.fl.setup(data=ab, whis=2)
```

![سبیل با ضریب عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_whis_numeric.png)

### رنگ جعبه: یک رنگ

گروه‌های باکس را رنگ کن یا یک رنگ بده.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color="teal")
```

![رنگ جعبه: یک رنگ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_single.png)

### رنگ جعبه: لیست

گروه‌های باکس را رنگ کن یا یک رنگ بده.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color=["teal", "gold"])
```

![رنگ جعبه: لیست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_list.png)

### رنگ جعبه: دیکشنری

گروه‌های باکس را رنگ کن یا یک رنگ بده.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(box_color={"Electronics": "green"})
```

![رنگ جعبه: دیکشنری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_color_dict.png)

### باکس افقی

واحد مقدار به محور افقی منتقل می‌شود.

```python
ax = sns.boxplot(data=ab, y="category", x="revenue", width=.52)
ax.fl.setup(unit="$", data=ab, id_col="order_id")
```

![باکس افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/box_horizontal.png)

</details>

<details markdown="1">
<summary>انواع دیگر نمودار و رنگ نقطه</summary>


### عنوان خودکار هیستوگرام

عنوان بازهٔ پرتکرار را توضیح می‌دهد.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto")
```

![عنوان خودکار هیستوگرام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_title.png)

### واحد هیستوگرام

ارتفاع ستون‌ها تعداد است، نه دلار.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(title="auto", unit="$")
```

![واحد هیستوگرام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_unit.png)

### هیستوگرام افقی

اگر محور داده Y است، خط میانگین یا میانه افقی است.

```python
ax = sns.histplot(data=df, y="revenue", bins=12)
ax.fl.setup(unit="$", horiz_line="median", data=df)
```

![هیستوگرام افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/hist_horizontal.png)

### نمودار پراکندگی

پراکندگی با مختصات واقعی نقاط کار می‌کند.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup()
```

![نمودار پراکندگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/scatter.png)

### رنگ نقطه: تکی

در دیکشنری نام واقعی گروه hue را وارد کن.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color="teal")
```

![رنگ نقطه: تکی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_single.png)

### رنگ نقطه: لیست

در دیکشنری نام واقعی گروه hue را وارد کن.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color=["teal", "gold"])
```

![رنگ نقطه: لیست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_list.png)

### رنگ نقطه: دیکشنری

در دیکشنری نام واقعی گروه hue را وارد کن.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(point_color={"Home": "green"})
```

![رنگ نقطه: دیکشنری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/point_color_dict.png)

### معرفی ستون hue

ستون گروه‌بندی را برای تطبیق منبع صریح معرفی کن.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue", hue="category")
ax.fl.setup(data=df, x="visits", y="revenue", hue="category")
```

![معرفی ستون hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/source_hue.png)

### فراوانی دسته‌ها

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.countplot(data=df, x="category")
ax.fl.setup()
```

![فراوانی دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_count.png)

### نقطه‌ای دسته‌ای

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![نقطه‌ای دسته‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_point.png)

### چگالی KDE

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.kdeplot(data=df, x="revenue")
ax.fl.setup(unit="$", vert_line="median", data=df)
```

![چگالی KDE](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_kde.png)

### توزیع تجمعی ECDF

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.ecdfplot(data=df, x="revenue")
ax.fl.setup(unit="$")
```

![توزیع تجمعی ECDF](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_ecdf.png)

### پراکندگی دسته‌ای

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
ax.fl.setup()
```

![پراکندگی دسته‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_strip.png)

### نقاط دسته‌ای بدون هم‌پوشانی

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.swarmplot(data=ab, x="category", y="revenue", size=3)
ax.fl.setup()
```

![نقاط دسته‌ای بدون هم‌پوشانی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_swarm.png)

### ویولن‌پلات ثابت

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.violinplot(data=ab, x="category", y="revenue")
ax.fl.setup(data=ab)
```

![ویولن‌پلات ثابت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_violin.png)

### ستونی افقی

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = sns.barplot(data=df, y="category", x="revenue", errorbar=None)
ax.fl.setup(unit="$")
```

![ستونی افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_horizontal_bar.png)

### ستون‌های مت‌پلات‌لیب

همان accessor بعد از رسم عادی کار می‌کند. پشتیبانی تعاملی به نوع نمودار بستگی دارد.

```python
ax = plt.gca()
ax.bar(s.index, s.values)
ax.fl.setup(unit="$")
```

![ستون‌های مت‌پلات‌لیب](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_raw_mpl.png)

### تعیین نوع نمودار: count

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.countplot(data=df, x="category")
ax.fl.setup(kind="count")
```

![تعیین نوع نمودار: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_count.png)

### تعیین نوع نمودار: hist

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
ax.fl.setup(kind="hist")
```

![تعیین نوع نمودار: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_hist.png)

### تعیین نوع نمودار: line

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup(kind="line")
```

![تعیین نوع نمودار: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_line.png)

### تعیین نوع نمودار: point

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
ax.fl.setup(kind="point")
```

![تعیین نوع نمودار: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_point.png)

### تعیین نوع نمودار: scatter

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
ax.fl.setup(kind="scatter")
```

![تعیین نوع نمودار: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_scatter.png)

### تعیین نوع نمودار: box

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(kind="box")
```

![تعیین نوع نمودار: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_box.png)

### تعیین نوع نمودار: heatmap

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
ax.fl.setup(kind="heatmap")
```

![تعیین نوع نمودار: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_heatmap.png)

### تعیین نوع نمودار: density

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.kdeplot(data=df, x="revenue")
ax.fl.setup(kind="density")
```

![تعیین نوع نمودار: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_density.png)

### تعیین نوع نمودار: ecdf

اگر تشخیص خودکار مبهم است، kind را مشخص کن؛ باید با اجزای نمودار هم‌خوان باشد.

```python
ax = sns.ecdfplot(data=df, x="revenue")
ax.fl.setup(kind="ecdf")
```

![تعیین نوع نمودار: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_ecdf.png)

### نوع: دسته‌ای

نوع نقاط دسته‌ای را صریح مشخص کن.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
ax.fl.setup(kind="categorical")
```

![نوع: دسته‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_categorical.png)

### نوع: ویولن

فقط برای نمودار ویولن واقعی.

```python
ax = sns.violinplot(data=ab, x="category", y="revenue")
ax.fl.setup(kind="violin")
```

![نوع: ویولن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/kind_explicit_violin.png)

</details>

## 7. داشبورد و خروجی

<details markdown="1">
<summary>تمام شکل‌های آدرس‌دهی، اشتراک و خروجی گرید</summary>


### سه پنل، یک خانهٔ خالی

شمارهٔ سطر و ستون از یک شروع می‌شود. خانهٔ چهارم قبل از setup خالی است.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
```

![سه پنل، یک خانهٔ خالی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_addresses.png)

</details>

### داشبورد ۲×۲ را کامل کن

عنوان و منبع یک‌بار در سطح شکل می‌آیند؛ خانهٔ خالی خودکار پنهان می‌شود.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(title="Q4 Dashboard", source="ERP 2026")
```

![داشبورد ۲×۲ را کامل کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/25_grid_2x2.png)

### دو نمودار کوچک و یک نمودار عریض

AB / CC یعنی دو پنل بالا و یک پنل تمام‌عرض پایین. همان چیدمان تیره می‌شود.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
g.fl.setup(title="Executive Mosaic", theme="dark")
```

![دو نمودار کوچک و یک نمودار عریض](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/26_mosaic_dark.png)

### خروجی اسلاید روشن از نمودار تیره

تصویر ذخیره‌شده واقعاً خروجی روشن است و نمودار در نوت‌بوک تیره می‌ماند.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
g.fl.setup(title="Executive Mosaic", theme="dark")
g.fl.save("slide.png", preset="slide", theme="light")
```

![خروجی اسلاید روشن از نمودار تیره](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/27_exported_light_slide.png)

<details markdown="1">
<summary>تمام شکل‌های آدرس‌دهی، اشتراک و خروجی گرید</summary>


### سه پنل با شماره

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(3)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1))
g.fl.setup()
```

![سه پنل با شماره](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_one.png)

### سطر و ستون ترتیبی

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(2, 2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(2, 1))
g.fl.setup()
```

![سطر و ستون ترتیبی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_positional.png)

### مختصات نام‌دار

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(rows=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(row=1, col=2))
g.fl.setup()
```

![مختصات نام‌دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_keywords.png)

### نام مفرد سطر و ستون

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(row=2, col=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 2))
g.fl.setup()
```

![نام مفرد سطر و ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_singular.png)

### محور X مشترک

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(1, 2, share_x=True)
sns.histplot(data=df, x="revenue", ax=g(1, 1))
sns.histplot(data=ab, x="revenue", ax=g(1, 2))
g.fl.setup()
```

![محور X مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_share_x.png)

### محور Y مشترک

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(1, 2, share_y=True)
sns.histplot(data=df, x="revenue", ax=g(1, 1))
sns.histplot(data=ab, x="revenue", ax=g(1, 2))
g.fl.setup()
```

![محور Y مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_share_y.png)

### اندازهٔ صریح گرید

از همین شکل دسترسی استفاده کن؛ پنل‌های خالی پیش‌فرض پنهان می‌شوند.

```python
g = fl.grid(1, 2, size=(10, 4))
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
g.fl.setup()
```

![اندازهٔ صریح گرید](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_size.png)

### خانهٔ خالی را حفظ کن

اگر می‌خواهی خانهٔ خالی برای بعد بماند، False بده.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(hide_empty=False)
```

![خانهٔ خالی را حفظ کن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_show_empty.png)

### یک راهنمای مشترک

راهنمای تکراری هر پنل را یک‌جا جمع کن.

```python
g = fl.grid(1, 2)
sns.barplot(data=grouped, x="category", y="revenue", hue="year", ax=g(1, 1))
sns.barplot(data=grouped, x="category", y="revenue", hue="year", ax=g(1, 2))
g.fl.setup(title="Two views", legend="shared")
```

![یک راهنمای مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_shared_legend.png)

### زیرعنوان کل شکل

زیرعنوان فقط یک‌بار روی کل داشبورد نوشته می‌شود.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(title="Dashboard", subtitle="Three views of the same data")
```

![زیرعنوان کل شکل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_subtitle.png)

### تنظیم مشترک پنل‌ها

پارامتر اضافی روی پنل‌هایی که جدا تنظیم نشده‌اند اعمال می‌شود.

```python
g = fl.grid(row=2, cols=2)
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g(1, 1))
sns.histplot(data=df, x="revenue", ax=g(1, 2))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g(2, 1))
g.fl.setup(max_labels=2)
```

![تنظیم مشترک پنل‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/grid_panel_defaults.png)

### خروجی با تابع fl.save

شکل اصلی را به تابع بده؛ DPI وضوح خروجی تصویری را تعیین می‌کند. متد save روی accessor هم همین کار را می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="light", dpi=180)
```

![خروجی با تابع fl.save](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_function.png)

### پریست خروجی: None

None ابعاد اصلی را نگه می‌دارد؛ پریست نام‌دار نسبت ابعاد فایل را تغییر می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset=None)
```

![پریست خروجی: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_none.png)

### پریست خروجی: "slide"

None ابعاد اصلی را نگه می‌دارد؛ پریست نام‌دار نسبت ابعاد فایل را تغییر می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="slide")
```

![پریست خروجی: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_slide.png)

### پریست خروجی: "paper"

None ابعاد اصلی را نگه می‌دارد؛ پریست نام‌دار نسبت ابعاد فایل را تغییر می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="paper")
```

![پریست خروجی: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_paper.png)

### پریست خروجی: "social"

None ابعاد اصلی را نگه می‌دارد؛ پریست نام‌دار نسبت ابعاد فایل را تغییر می‌دهد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", preset="social")
```

![پریست خروجی: "social"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_preset_social.png)

### تم خروجی: current

تغییر ظاهر فایل خروجی نمودار اصلی را عوض نمی‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", theme="current")
```

![تم خروجی: current](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_theme_current.png)

### تم خروجی: dark

تغییر ظاهر فایل خروجی نمودار اصلی را عوض نمی‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
ax.fl.save("slide.png", theme="dark")
```

![تم خروجی: dark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/export_theme_dark.png)

</details>

## 8. نمودار تعاملی Plotly

### همان نمودار، خروجی تعاملی

فقط interactive=True جدید است. تصویر واقعاً از Plotly رندر شده؛ سلول را اجرا کن تا hover و زوم کار کنند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fig = ax.fl.setup(title="auto", unit="$", bar_color={"Electronics": "green"}, interactive=True)
fig
```

![همان نمودار، خروجی تعاملی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/28_interactive_preview.png)

<details markdown="1">
<summary>حالت‌های دیگر تبدیل تعاملی</summary>


### شناسهٔ پرت در Hover

همان زیرمجموعه و ستون شناسه را معرفی کن. تصویر ثابت hover را اجرا نمی‌کند؛ در شکل برگشتی روی نقطهٔ پرت برو.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fig = ax.fl.setup(data=ab, id_col="order_id", unit="$", interactive=True)
fig
```

![شناسهٔ پرت در Hover](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_box.png)

### موزاییک تعاملی

گرید هم با همین گزینه تبدیل می‌شود. نمودارهای پشتیبانی‌نشده خطای روشن می‌دهند.

```python
g = fl.grid("AB / CC")
sns.barplot(data=df, x="category", y="revenue", errorbar=None, ax=g("A"))
sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False, ax=g("B"))
sns.lineplot(data=trend, x="date", y="sales_k", hue="region", ax=g("C"))
fig = g.fl.setup(title="Executive Mosaic", interactive=True)
fig
```

![موزاییک تعاملی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_grid.png)

### ۱۰ هزار نقطه با Scattergl

نوع trace واقعاً Scattergl است. سرعت واقعی به سخت‌افزار و مرورگر بستگی دارد؛ ۶۰ فریم تضمین نمی‌شود.

```python
large = np.random.default_rng(42).normal(size=(10000, 2))
ax = sns.scatterplot(x=large[:, 0], y=large[:, 1], alpha=.3, s=12)
fig = ax.fl.setup(show_marker=False, interactive=True)
fig
```

![۱۰ هزار نقطه با Scattergl](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_webgl.png)

### نمودار مت‌پلات‌لیب را هم نگه دار

بعد از setup معمولی to_plotly() را بزن. پیش‌فرض close_mpl=False است؛ True بعد از تبدیل موفق شکل‌ اصلی را می‌بندد.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
fig = ax.fl.to_plotly()
fig
```

![نمودار مت‌پلات‌لیب را هم نگه دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_keep_mpl.png)

### بستن شکل اصلی هنگام تبدیل

شکل اصلی پس از تبدیل موفق بسته می‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
fig = ax.fl.to_plotly(close_mpl=True)
fig
```

![بستن شکل اصلی هنگام تبدیل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/interactive_close_mpl.png)

</details>

## 9. گزارش، جدول و ابزارهای کمکی

**[آموزش کامل تصویری توابع کمکی، پارامتر به پارامتر](HELPERS.fa.md)**

### گزارش متنی نمودار

متن واقعی از نمودار، نه خلاصهٔ ساختگی.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(unit="$")
print(ax.fl.insights().to_markdown())
```

![گزارش متنی نمودار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_insights.png)

<details>
<summary>متن واقعی قابل کپی</summary>
<pre># Chart insights

## bar
- Displayed values: 4; min: 29573.2; max: 82044.5; mean: 54888
- Max: 82,044.533 (visible)
- Min: 29,573.2 (visible)
- 61,070.6 (visible)
- 46,863.6 (visible)
</pre>
</details>

### خلاصهٔ باکس‌پلات

شیء گزارش دو جدول summary و outliers دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
report = ax.fl.report()
report.summary
```

![خلاصهٔ باکس‌پلات](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_box.png)

### شناسهٔ داده‌های پرت

جدول معتبر شناسه‌های اصلی را هم دارد.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
report = ax.fl.report()
report.outliers
```

![شناسهٔ داده‌های پرت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/report_box_outliers.png)

### پروفایل ستون‌ها

نوع، دادهٔ گمشده و خلاصهٔ واقعی ستون‌ها را ببین.

```python
fl.profile_data(df)
```

![پروفایل ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/profile.png)

### یافتن داده‌های پرت گروهی

برای هر دسته جداگانه محدودهٔ IQR محاسبه کن و شناسه را نگه دار.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col="order_id")
```

![یافتن داده‌های پرت گروهی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/outlier_helper.png)

### یافتن پرت در کل داده

بدون group_col محدوده برای کل داده محاسبه می‌شود.

```python
fl.flag_outliers(df, "revenue", id_col="order_id", whis=1.5)
```

![یافتن پرت در کل داده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/outlier_ungrouped.png)

### قالب‌بندی جدول

خروجی Styler واقعی پانداس از میانگین دسته‌هاست؛ دادهٔ اصلی تغییر نمی‌کند.

```python
fl.style_table(s.to_frame(), caption="Mean revenue", fmt={"revenue": "${:,.0f}"}, bar_cols=["revenue"])
```

![قالب‌بندی جدول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/styled_table.png)

### مقایسهٔ دو سال

هر خط دو مقدار واقعی یک دسته را وصل می‌کند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="$")
```

![مقایسهٔ دو سال](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/dumbbell.png)

### پارتو: رتبه و سهم تجمعی

درآمد را جمع می‌زند و سهم تجمعی را نشان می‌دهد؛ مقدارها باید نامنفی باشند.

```python
fl.pareto(df, x="category", y="revenue", unit="$")
```

![پارتو: رتبه و سهم تجمعی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/pareto.png)

### پارتو بر اساس تعداد

اگر y را ندهی، ردیف‌ها شمارش می‌شوند.

```python
fl.pareto(df, x="category")
```

![پارتو بر اساس تعداد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/pareto_count.png)

### انتخاب خودکار نمودار

بدون نام ستون، یک نمای کلی و محدود از داده می‌سازد.

```python
fl.show(df)
```

![انتخاب خودکار نمودار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show.png)

### یک ویژگی

ستون عددی نمودار توزیع می‌سازد.

```python
fl.show(df, x="revenue")
```

![یک ویژگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_one.png)

### دو ویژگی

دو ستون عددی، نمودار پراکندگی.

```python
fl.show(df, x="visits", y="revenue")
```

![دو ویژگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_two.png)

### لیست ستون‌ها

لیست روی یک محور، چند نمودار می‌سازد.

```python
fl.show(df, x=["revenue", "visits"])
```

![لیست ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/auto_show_list.png)

<details markdown="1">
<summary>تنظیمات جلسه و بازگردانی</summary>


### تنظیم پیش‌فرض جلسه

پیش‌فرض نمودارهای بعد را تعیین کن؛ با fl.reset() برگرد.

```python
fl.use(theme="dark")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم پیش‌فرض جلسه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_use.png)

### تم موقت

با خروج از بلوک، تنظیمات قبلی برمی‌گردد.

```python
with fl.style(theme="dark"):
    ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
    ax.fl.setup()
```

![تم موقت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_style.png)

### بازگردانی پیش‌فرض جلسه

fl.reset() پیش‌فرض‌های جلسه را برمی‌گرداند؛ ax.fl.reset() فقط ظاهر همان نمودار را بازمی‌گرداند.

```python
fl.use(theme="dark")
fl.reset()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![بازگردانی پیش‌فرض جلسه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_reset.png)

### بازگشت نمودار به حالت اصلی

نمودار اصلی می‌ماند؛ تغییرات مربوط به accessor برمی‌گردند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup(bar_color="green")
ax.fl.reset()
```

![بازگشت نمودار به حالت اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/chart_reset.png)

</details>

<details markdown="1">
<summary>سازگاری: کنترل‌های روش نسخهٔ قبلی</summary>


### دو دستهٔ اول

بقیهٔ دسته‌ها در Other جمع می‌شوند.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=2)
```

![دو دستهٔ اول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top.png)

### دو دستهٔ آخر

top منفی دسته‌های کم‌مقدار را نگه می‌دارد.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=-2)
```

![دو دستهٔ آخر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_bottom.png)

### نام جایگزین top

top یا top_n را به‌تنهایی بنویس.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top_n=2)
```

![نام جایگزین top](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top_n.png)

### نگاهی به دستهٔ پایین رتبه

با focus دستهٔ Toys در Other پنهان نمی‌شود.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, top=2, focus="Toys")
```

![نگاهی به دستهٔ پایین رتبه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_top_focus.png)

### خط مرجع عددی

فاصله از عدد هدف را ببین.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref=65000)
```

![خط مرجع عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_number.png)

### خط میانگین

میانگین مقدارهای نمایش‌داده‌شده.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref="mean")
```

![خط میانگین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_mean.png)

### خط میانه

میانهٔ مقدارهای نمایش‌داده‌شده.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref="median")
```

![خط میانه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_median.png)

### خط مرجع نام‌دار

برای خطوط مرجع نام بگذار.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, ref={"Target":65000,"Avg":"mean"})
```

![خط مرجع نام‌دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_ref_dict.png)

### خاموش کردن برچسب‌ها

داده و ستون‌ها می‌مانند؛ مارکرها حذف می‌شوند.

```python
ax = fl.sns.barplot(data=df, x="category", y="revenue", errorbar=None, highlights=False)
```

![خاموش کردن برچسب‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_highlights.png)

### برچسب مستقیم: "auto"

این گزینهٔ روش ۰٫۳ است، نه پارامتر accessor.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels="auto")
```

![برچسب مستقیم: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_auto.png)

### برچسب مستقیم: True

این گزینهٔ روش ۰٫۳ است، نه پارامتر accessor.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels=True)
```

![برچسب مستقیم: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_true.png)

### برچسب مستقیم: False

این گزینهٔ روش ۰٫۳ است، نه پارامتر accessor.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, direct_labels=False)
```

![برچسب مستقیم: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_direct_false.png)

### چند ویژگی دسته‌ای

لیست نام ستون‌ها پنل جدا می‌سازد.

```python
fl.sns.barplot(data=df, x=["category", "order_id"], y="revenue", top=3, errorbar=None)
```

![چند ویژگی دسته‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_x_list.png)

### چند ویژگی عددی

هر معیار محور جداگانه دارد.

```python
fl.sns.barplot(data=df, x="category", y=["revenue","visits"], errorbar=None)
```

![چند ویژگی عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_y_list.png)

### تاریخ و بازه

روش قبلی برای تاریخ و بازه از ref استفاده می‌کند.

```python
ax = fl.sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None, ref={"Launch":"2026-06-01","Promo":("2026-08-01","2026-10-01")})
```

![تاریخ و بازه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_date_refs.png)

### بهبود محور موجود

این تابع سازگار با نسخهٔ قبلی روی نمودار عادی کار می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="bar", unit="$")
```

![بهبود محور موجود](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_polish.png)

### روش قدیمی Matplotlib

خروجی همچنان شیء اصلی مت‌پلات‌لیب است.

```python
fl.plt.bar(s.index, s.values)
```

![روش قدیمی Matplotlib](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/legacy_plt.png)

</details>

<details markdown="1">
<summary>تنظیمات جلسه و بازگردانی</summary>


### برچسب مستقیم ستون‌ها

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax)
```

![برچسب مستقیم ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_labels.png)

### تنظیم ظاهر محور

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=True)
```

![تنظیم ظاهر محور](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_style.png)

### افزودن خط عددی

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, axis="y", label="Target")
```

![افزودن خط عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_reference.png)

### انتخاب نقاط مهم

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, kind="line")
```

![انتخاب نقاط مهم](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_annotate.png)

### ساخت محورهای عادی

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
fig, axes = fl.make_grid(1, 2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=axes[0])
sns.histplot(data=df,x="revenue",ax=axes[1])
```

![ساخت محورهای عادی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_make_grid.png)

### ساخت گرید جفتی

تابع کمکی را روی دادهٔ واقعی اجرا کن.

```python
fl.clean_pairplot(ab, vars=["visits","revenue"], hue="category", corner=True, height=2.7)
```

![ساخت گرید جفتی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_pairplot.png)

### وضعیت مارکرها

خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup()
ax.figure.canvas.draw()
fl.get_marks(ax)
```

![وضعیت مارکرها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_marks.png)

### تمام نقاط کاندید

خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
ax.fl.setup()
fl.get_chart_report(ax)
```

![تمام نقاط کاندید](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_chart_report.png)

### محاسبهٔ مستقل باکس

خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", "category", id_col="order_id").summary
```

![محاسبهٔ مستقل باکس](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_box_report.png)

### پرت‌های محاسبه‌شده

خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", "category", id_col="order_id").outliers
```

![پرت‌های محاسبه‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_box_report_outliers.png)

### نقاط مهم: line

تابع نقاط واقعی انتخاب‌شده و دلیل انتخاب را برمی‌گرداند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="line")])
```

![نقاط مهم: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_line.png)

### نقاط مهم: scatter

تابع نقاط واقعی انتخاب‌شده و دلیل انتخاب را برمی‌گرداند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="scatter")])
```

![نقاط مهم: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_scatter.png)

### نقاط مهم: bar

تابع نقاط واقعی انتخاب‌شده و دلیل انتخاب را برمی‌گرداند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="bar")])
```

![نقاط مهم: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_bar.png)

### نقاط مهم: density

تابع نقاط واقعی انتخاب‌شده و دلیل انتخاب را برمی‌گرداند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="density")])
```

![نقاط مهم: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_density.png)

### نقاط مهم: hist

تابع نقاط واقعی انتخاب‌شده و دلیل انتخاب را برمی‌گرداند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [1,4,2,5,3], kind="hist")])
```

![نقاط مهم: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_points_hist.png)

### نمایش عدد فشرده

فقط متن تغییر می‌کند، نه عدد اصلی.

```python
print(fl.format_number(65432))
print(fl.human_fmt(65432))
```

![نمایش عدد فشرده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_format_default.png)

### قالب عدد دلخواه

قالب نمایش، دقت و جداکننده را تعیین می‌کند.

```python
print(fl.format_number(65432.5, ",.1f"))
```

![قالب عدد دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_format_custom.png)

### ابعاد پیشنهادی

ابعاد پیشنهادی بر حسب اینچ هستند.

```python
print(fl.content_size("bar", x_categories=10, x_label_chars=15))
```

![ابعاد پیشنهادی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/helper_layout_inspect.png)

### تنظیم جلسه preset: "clean"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(preset="clean")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_clean.png)

### تنظیم جلسه preset: "story"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(preset="story")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_story.png)

### تنظیم جلسه preset: "eda"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(preset="eda")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_eda.png)

### تنظیم جلسه preset: "paper"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(preset="paper")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_preset_paper.png)

### تنظیم جلسه title: "auto"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(title="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_auto.png)

### تنظیم جلسه title: "Sales by category"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(title="Sales by category")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه title: "Sales by category"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_sales_by_category.png)

### تنظیم جلسه title: True

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(title=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_true.png)

### تنظیم جلسه title: False

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(title=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_title_false.png)

### تنظیم جلسه direct_labels: "auto"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(direct_labels="auto")
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_auto.png)

### تنظیم جلسه direct_labels: True

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(direct_labels=True)
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_true.png)

### تنظیم جلسه direct_labels: False

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(direct_labels=False)
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_direct_labels_false.png)

### تنظیم جلسه source: "ERP 2026"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(source="ERP 2026")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_source_erp_2026.png)

### تنظیم جلسه unit: "$"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(unit="$")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_unit_usd.png)

### تنظیم جلسه font: "Farinam Sans"

یک‌بار برای نمودارهای بعد تنظیم کن.

```python
fl.use(font="Farinam Sans")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![تنظیم جلسه font: "Farinam Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_font_farinam_sans.png)

### تنظیم جلسه dpi

مقدار واقعی تنظیم را چاپ کن. تنظیم نمایش نوت‌بوک به محیط نمایش بستگی دارد.

```python
config=fl.use(dpi=180)
print(config.dpi)
```

![تنظیم جلسه dpi](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_dpi.png)

### تنظیم جلسه pandas_options

مقدار واقعی تنظیم را چاپ کن. تنظیم نمایش نوت‌بوک به محیط نمایش بستگی دارد.

```python
config=fl.use(pandas_options=False)
print(config.pandas_options)
```

![تنظیم جلسه pandas_options](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_pandas_options.png)

### تنظیم جلسه dual_svg

مقدار واقعی تنظیم را چاپ کن. تنظیم نمایش نوت‌بوک به محیط نمایش بستگی دارد.

```python
config=fl.use(dual_svg=True)
print(config.dual_svg)
```

![تنظیم جلسه dual_svg](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/session_dual_svg.png)

</details>

## 10. تقلب‌نامهٔ یک‌صفحه‌ای

این برگه خلاصهٔ گزینه‌هایی است که در قدم‌های قبلی اجرا کردی. برای دامنهٔ کامل عددی یا جزئیات اعتبارسنجی، [جدول API](API.md) را ببین.

| کار | پارامترها |
|---|---|
| مارکرها | `show_marker`, `marker_mode`, `max_labels`, `box_stats`, `x_marker`, `y_marker` |
| رنگ‌ها | `color`, `bar_color`, `line_color`, `point_color`, `box_color`, `palette`, `alpha`, `focus` |
| خط و بازه | `horiz_line`, `vert_line`, `note` |
| محور و نمایش | `x_lim`, `y_lim`, `x_scale`, `y_scale`, `invert_x`, `invert_y`, `unit`, `x_unit`, `y_unit`, `compact`, `decimals`, `rotate_x` |
| متن | `title`, `subtitle`, `source`, `x_label`, `y_label` |
| ظاهر | `size`, `theme`, `preset`, `legend`, `spines`, `grid`, `font_size`, `font`, `rtl` |
| تحلیل | `stats`, `pct`, `pct_change`, `diff`, `sort`, `mask_upper`, `show_n` |
| منبع | `data`, `id_col`, `x`, `y`, `hue`, `whis`, `kind` |
| تبدیل | `interactive` |

**گرید:** `fl.grid(3)`، `fl.grid(2, 2)`، `fl.grid(rows=2, cols=2)`، `fl.grid("AB / CC")` · `g(1)`، `g(1, 2)`، `g(row=1, col=2)`، `g("A")`

**گزارش و خروجی:** `ax.fl.insights().to_markdown()` · `ax.fl.report()` · `g.fl.save("slide.png", theme="light")` · `ax.fl.to_plotly()`

**نسخهٔ قابل چاپ (افقی)**

![Farinam Lab cheat sheet](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/cheat_sheet.png)

[مرجع کامل پارامترها](API.md) · [مثال‌های بیشتر](COOKBOOK.md) · [محدودیت‌های تبدیل تعاملی](interactive-bridge.md) · [گالری همهٔ خانواده‌ها و توابع](gallery/index.md) · [همهٔ توابع عمومی](reference/functions.md)
