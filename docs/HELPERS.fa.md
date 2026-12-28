# آموزش تصویری توابع کمکی

> **نسخهٔ ۰٫۷٫۰:** [آموزش عملی نسخهٔ ۰٫۷٫۰](guides/analysis-workflows.fa.md)؛ همبستگی، Top/Bottom، انتخاب Hue و رجیستری داده‌های پرت بدون Widget.


در هر مثال فقط یک آرگومان فارینام‌لب یا یک فرم ورودی را تغییر بده و خروجی واقعی همان سلول را ببین. همهٔ مثال‌ها روی نسخهٔ ۰٫۴٫۲ اجرا شده‌اند. برای توابع جدولی و متنی، تصویر از دادهٔ برگشتی یا مقدار چاپ‌شده ساخته شده و برای Plotly و Styler رندر مرورگر استفاده شده است. ابتدا سلول دادهٔ تمرینی را اجرا کن. مثال‌ها مستقل‌اند؛ در صورت نیاز بین سلول‌ها تنظیم جلسه و چیدمان را بازنشانی کن.

پوشش شامل امضای توابع کمکی، حالت‌های نام‌دار اختصاصی Farinam و فرم‌های معتبر ورودی است. عددها، رنگ‌ها و رشته‌های قالب بی‌نهایت مقدار دارند و به‌جای فهرست بی‌پایان، نمونهٔ هر فرم آمده است. **kwargs که به سیبرن، مت‌پلات‌لیب یا Plotly منتقل می‌شوند تابع API همان کتابخانه‌اند؛ کنترل‌های اختصاصی Farinam در آموزش اصلی نیز پوشش داده شده‌اند.

[آموزش اصلی](TUTORIAL.fa.md) · [English](HELPERS.md)

## داده‌های تمرینی (یک‌بار اجرا کن)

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

![Sample data](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/00_sample_data.png)

## فهرست توابع

[style_table](#style_table) · [dumbbell](#dumbbell) · [pareto](#pareto) · [flag_outliers](#flag_outliers) · [profile_data](#profile_data) · [boxplot_report](#boxplot_report) · [get_boxplot_report](#get_boxplot_report) · [BoxplotReport](#boxplotreport) · [important_points](#important_points) · [Point](#point) · [Mark](#mark) · [format_number](#format_number) · [human_fmt](#human_fmt) · [PALETTE](#palette) · [label_bars](#label_bars) · [style_ax](#style_ax) · [add_refline](#add_refline) · [annotate](#annotate) · [get_marks](#get_marks) · [get_chart_report](#get_chart_report) · [insights](#insights) · [InsightReport](#insightreport) · [configure_layout](#configure_layout) · [LayoutPolicy](#layoutpolicy) · [get_layout_policy](#get_layout_policy) · [reset_layout_policy](#reset_layout_policy) · [content_size](#content_size) · [make_grid](#make_grid) · [share_legend](#share_legend) · [clean_pairplot](#clean_pairplot) · [show](#show) · [polish](#polish) · [use](#use) · [style](#style) · [setup_notebook](#setup_notebook) · [reset](#reset) · [reset_notebook](#reset_notebook) · [grid](#grid) · [save](#save) · [mark_plotly](#mark_plotly) · [get_plotly_report](#get_plotly_report)

<a id="style_table"></a>
## `fl.style_table`

`style_table(df, caption=None, fmt=None, bar_cols=None, hide_index=False)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>df · 3 مثال</summary>


### ورودی DataFrame

جدول میانگین دسته‌ها.

```python
fl.style_table(s.to_frame().reset_index())
```

![ورودی DataFrame](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_frame.png)

### ورودی Series

Series به جدول تک‌ستونه تبدیل می‌شود.

```python
fl.style_table(s)
```

![ورودی Series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_series.png)

### مقدار گمشده

مقدار عددی گمشده با خط تیره نمایش داده می‌شود.

```python
fl.style_table(pd.DataFrame({"name":["A","B"], "value":[35.2, np.nan]}))
```

![مقدار گمشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_df_missing.png)

</details>

<details markdown="1">
<summary>caption · 1 مثال</summary>


### عنوان جدول

مقادیر اصلی عوض نمی‌شوند.

```python
fl.style_table(s.to_frame().reset_index(), caption="Average revenue")
```

![عنوان جدول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_caption_text.png)

</details>

<details markdown="1">
<summary>fmt · 3 مثال</summary>


### قالب رشته‌ای هر ستون

برای هر ستون یک رشتهٔ قالب در دیکشنری بده.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"revenue": "{:,.0f} USD"})
```

![قالب رشته‌ای هر ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_string.png)

### قالب تابعی

تابع هر مقدار را می‌گیرد؛ دادهٔ اصلی تغییر نمی‌کند.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"revenue": lambda v: f"{v/1000:.1f}K"})
```

![قالب تابعی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_callable.png)

### قالب چند ستون

هر ستون انتخاب‌شده قالب جدا دارد.

```python
fl.style_table(s.to_frame().reset_index(), fmt={"category": str.upper, "revenue": "{:,.0f}"})
```

![قالب چند ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_fmt_multiple.png)

</details>

<details markdown="1">
<summary>bar_cols · 3 مثال</summary>


### میله داخل سلول

ستون‌های عددی را با نام انتخاب کن.

```python
fl.style_table(s.to_frame().reset_index(), bar_cols=["revenue"])
```

![میله داخل سلول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_one.png)

### میله برای چند ستون

هر ستون عددیِ فهرست قالب می‌گیرد.

```python
fl.style_table(pair, bar_cols=["2025", "2026"])
```

![میله برای چند ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_multiple.png)

### بدون میلهٔ سلولی

None سلول‌ها را معمولی نگه می‌دارد.

```python
fl.style_table(s.to_frame().reset_index(), bar_cols=None)
```

![بدون میلهٔ سلولی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_bar_cols_none.png)

</details>

<details markdown="1">
<summary>hide_index · 2 مثال</summary>


### پنهان‌کردن ایندکس

فقط نمایش ایندکس حذف می‌شود.

```python
fl.style_table(s.to_frame().reset_index(), hide_index=True)
```

![پنهان‌کردن ایندکس](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_hide_index_true.png)

### نمایش ایندکس

ایندکس قابل دیدن می‌ماند.

```python
fl.style_table(s.to_frame().reset_index(), hide_index=False)
```

![نمایش ایندکس](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_table_hide_index_false.png)

</details>

<a id="dumbbell"></a>
## `fl.dumbbell`

`dumbbell(data: pandas.core.frame.DataFrame, y: str, left: str, right: str, *, sort: bool = True, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>data · 1 مثال</summary>


### دادهٔ ورودی

از ستون‌های نام‌دار DataFrame استفاده کن.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![دادهٔ ورودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_data_frame.png)

</details>

<details markdown="1">
<summary>focus · 8 مثال</summary>


### یک دسته

فقط دستهٔ نام‌برده برجسته می‌شود.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="Electronics")
```

![یک دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_name.png)

### لیست دسته‌ها

چند دسته را برجسته کن.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=["Home","Electronics"])
```

![لیست دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_list.png)

### تاپل دسته‌ها

تاپل مانند لیست عمل می‌کند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=("Home","Electronics"))
```

![تاپل دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_tuple.png)

### مجموعهٔ دسته‌ها

مجموعه هم نام‌ها را انتخاب می‌کند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus={"Home","Electronics"})
```

![مجموعهٔ دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_set.png)

### دیکشنری رنگ دسته‌ها

به هر دسته رنگ بده.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus={"Electronics":"green","Toys":"red"})
```

![دیکشنری رنگ دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_dict.png)

### بیشترین امتیاز

در dumbbell امتیاز اختلاف راست و چپ است؛ در Pareto مجموع نمایش‌داده‌شده.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="top")
```

![بیشترین امتیاز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_top.png)

### کمترین امتیاز

کمترین امتیاز برجسته می‌شود.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus="bottom")
```

![کمترین امتیاز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_bottom.png)

### بدون تمرکز

همهٔ دسته‌ها رنگ عادی می‌گیرند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", focus=None)
```

![بدون تمرکز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_focus_none.png)

</details>

<details markdown="1">
<summary>unit · 3 مثال</summary>


### نمایش واحد پول

قالب نمایش داده را تغییر نمی‌دهد.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="$")
```

![نمایش واحد پول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_currency.png)

### واحد متنی دلخواه

واحد دلخواه نمایش داده می‌شود.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit="USD")
```

![واحد متنی دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_custom.png)

### بدون واحد

مقادیر بدون واحد.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", unit=None)
```

![بدون واحد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_unit_none.png)

</details>

<details markdown="1">
<summary>title · 5 مثال</summary>


### عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title="auto")
```

![عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_auto.png)

### عنوان خودکار با True

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=True)
```

![عنوان خودکار با True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_true.png)

### عنوان دلخواه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title="Comparison of categories")
```

![عنوان دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_custom.png)

### بدون عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=False)
```

![بدون عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_false.png)

### حفظ عنوان موجود

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", title=None)
```

![حفظ عنوان موجود](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_title_none.png)

</details>

<details markdown="1">
<summary>ax · 2 مثال</summary>


### رسم روی محور انتخابی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, ax = plt.subplots(figsize=(8, 4))
fl.dumbbell(pair, y="category", left="2025", right="2026", ax=ax)
```

![رسم روی محور انتخابی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_ax_supplied.png)

### ساخت محور جدید

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", ax=None)
```

![ساخت محور جدید](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_ax_none.png)

</details>

<details markdown="1">
<summary>y · 1 مثال</summary>


### ستون دسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![ستون دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_y_category.png)

</details>

<details markdown="1">
<summary>left · 1 مثال</summary>


### ستون نقطهٔ چپ

نقطهٔ توخالی مقدار ستون چپ است.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026")
```

![ستون نقطهٔ چپ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_left_first.png)

</details>

<details markdown="1">
<summary>right · 1 مثال</summary>


### ستون نقطهٔ راست

با جابه‌جایی ستون‌ها علامت اختلاف برعکس می‌شود.

```python
fl.dumbbell(pair, y="category", left="2026", right="2025")
```

![ستون نقطهٔ راست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_right_reverse.png)

</details>

<details markdown="1">
<summary>sort · 2 مثال</summary>


### مرتب‌سازی اختلاف: True

True براساس اختلاف علامت‌دار مرتب می‌کند و False ترتیب داده را حفظ می‌کند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", sort=True)
```

![مرتب‌سازی اختلاف: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_sort_true.png)

### مرتب‌سازی اختلاف: False

True براساس اختلاف علامت‌دار مرتب می‌کند و False ترتیب داده را حفظ می‌کند.

```python
fl.dumbbell(pair, y="category", left="2025", right="2026", sort=False)
```

![مرتب‌سازی اختلاف: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_dumbbell_sort_false.png)

</details>

<a id="pareto"></a>
## `fl.pareto`

`pareto(data: pandas.core.frame.DataFrame, x: str, y: str | None = None, *, top: int = 10, focus=None, unit: str | None = None, title: str | bool = 'auto', ax=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>data · 1 مثال</summary>


### دادهٔ ورودی

از ستون‌های نام‌دار DataFrame استفاده کن.

```python
fl.pareto(df, x="category", y="revenue")
```

![دادهٔ ورودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_data_frame.png)

</details>

<details markdown="1">
<summary>focus · 8 مثال</summary>


### یک دسته

فقط دستهٔ نام‌برده برجسته می‌شود.

```python
fl.pareto(df, x="category", y="revenue", focus="Electronics")
```

![یک دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_name.png)

### لیست دسته‌ها

چند دسته را برجسته کن.

```python
fl.pareto(df, x="category", y="revenue", focus=["Home","Electronics"])
```

![لیست دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_list.png)

### تاپل دسته‌ها

تاپل مانند لیست عمل می‌کند.

```python
fl.pareto(df, x="category", y="revenue", focus=("Home","Electronics"))
```

![تاپل دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_tuple.png)

### مجموعهٔ دسته‌ها

مجموعه هم نام‌ها را انتخاب می‌کند.

```python
fl.pareto(df, x="category", y="revenue", focus={"Home","Electronics"})
```

![مجموعهٔ دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_set.png)

### دیکشنری رنگ دسته‌ها

به هر دسته رنگ بده.

```python
fl.pareto(df, x="category", y="revenue", focus={"Electronics":"green","Toys":"red"})
```

![دیکشنری رنگ دسته‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_dict.png)

### بیشترین امتیاز

در dumbbell امتیاز اختلاف راست و چپ است؛ در Pareto مجموع نمایش‌داده‌شده.

```python
fl.pareto(df, x="category", y="revenue", focus="top")
```

![بیشترین امتیاز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_top.png)

### کمترین امتیاز

کمترین امتیاز برجسته می‌شود.

```python
fl.pareto(df, x="category", y="revenue", focus="bottom")
```

![کمترین امتیاز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_bottom.png)

### بدون تمرکز

همهٔ دسته‌ها رنگ عادی می‌گیرند.

```python
fl.pareto(df, x="category", y="revenue", focus=None)
```

![بدون تمرکز](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_focus_none.png)

</details>

<details markdown="1">
<summary>unit · 3 مثال</summary>


### نمایش واحد پول

قالب نمایش داده را تغییر نمی‌دهد.

```python
fl.pareto(df, x="category", y="revenue", unit="$")
```

![نمایش واحد پول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_currency.png)

### واحد متنی دلخواه

واحد دلخواه نمایش داده می‌شود.

```python
fl.pareto(df, x="category", y="revenue", unit="USD")
```

![واحد متنی دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_custom.png)

### بدون واحد

مقادیر بدون واحد.

```python
fl.pareto(df, x="category", y="revenue", unit=None)
```

![بدون واحد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_unit_none.png)

</details>

<details markdown="1">
<summary>title · 5 مثال</summary>


### عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", title="auto")
```

![عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_auto.png)

### عنوان خودکار با True

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", title=True)
```

![عنوان خودکار با True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_true.png)

### عنوان دلخواه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", title="Comparison of categories")
```

![عنوان دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_custom.png)

### بدون عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", title=False)
```

![بدون عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_false.png)

### حفظ عنوان موجود

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", title=None)
```

![حفظ عنوان موجود](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_title_none.png)

</details>

<details markdown="1">
<summary>ax · 2 مثال</summary>


### رسم روی محور انتخابی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, ax = plt.subplots(figsize=(8, 4))
fl.pareto(df, x="category", y="revenue", ax=ax)
```

![رسم روی محور انتخابی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_ax_supplied.png)

### ساخت محور جدید

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", ax=None)
```

![ساخت محور جدید](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_ax_none.png)

</details>

<details markdown="1">
<summary>x · 1 مثال</summary>


### ستون دسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue")
```

![ستون دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_x_category.png)

</details>

<details markdown="1">
<summary>y · 2 مثال</summary>


### مجموع معیار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue")
```

![مجموع معیار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_y_metric.png)

### شمارش ردیف‌ها

بدون معیار، ردیف‌ها شمرده می‌شوند.

```python
fl.pareto(df, x="category", y=None)
```

![شمارش ردیف‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_y_count.png)

</details>

<details markdown="1">
<summary>top · 2 مثال</summary>


### گروه‌های اول و سایر

Other بقیه را جمع می‌کند؛ سهم کل همچنان ۱۰۰٪ است.

```python
fl.pareto(df, x="category", y="revenue", top=2)
```

![گروه‌های اول و سایر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_top_limited.png)

### تعداد کافی برای همه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.pareto(df, x="category", y="revenue", top=10)
```

![تعداد کافی برای همه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_pareto_top_all.png)

</details>

<a id="flag_outliers"></a>
## `fl.flag_outliers`

`flag_outliers(df, col, group_col=None, id_col=None, whis=1.5, *, min_group_size=4)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>df · 1 مثال</summary>


### دادهٔ ورودی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue")
```

![دادهٔ ورودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_df_frame.png)

</details>

<details markdown="1">
<summary>col · 1 مثال</summary>


### تغییر ستون معیار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "visits")
```

![تغییر ستون معیار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_col_other.png)

</details>

<details markdown="1">
<summary>group_col · 4 مثال</summary>


### یک محدودهٔ کلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col=None)
```

![یک محدودهٔ کلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_none.png)

### محدودهٔ جدا برای هر دسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category")
```

![محدودهٔ جدا برای هر دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_str.png)

### چند ستون گروه‌بندی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df.assign(channel=np.tile(["Online","Store"],60)), "revenue", group_col=["category","channel"])
```

![چند ستون گروه‌بندی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_list.png)

### تاپل ستون‌های گروه‌بندی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df.assign(channel=np.tile(["Online","Store"],60)), "revenue", group_col=("category","channel"))
```

![تاپل ستون‌های گروه‌بندی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_group_col_tuple.png)

</details>

<details markdown="1">
<summary>id_col · 2 مثال</summary>


### استفاده از ایندکس منبع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col=None)
```

![استفاده از ایندکس منبع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_id_col_none.png)

### شناسهٔ واقعی سفارش‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category", id_col="order_id")
```

![شناسهٔ واقعی سفارش‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_id_col_column.png)

</details>

<details markdown="1">
<summary>whis · 3 مثال</summary>


### محدودهٔ سخت‌گیرانه‌تر

ضریب نامنفی کوچک‌تر موارد بیشتری را علامت می‌زند.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=0.5)
```

![محدودهٔ سخت‌گیرانه‌تر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_strict.png)

### محدودهٔ متداول

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=1.5)
```

![محدودهٔ متداول](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_standard.png)

### محدودهٔ بازتر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category", whis=3)
```

![محدودهٔ بازتر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_whis_wide.png)

</details>

<details markdown="1">
<summary>min_group_size · 2 مثال</summary>


### ردکردن گروه‌های کوچک

هر دسته فقط ۳۰ ردیف دارد؛ هیچ گروهی واجد شرایط نیست.

```python
fl.flag_outliers(df, "revenue", group_col="category", min_group_size=40)
```

![ردکردن گروه‌های کوچک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_min_group_size_high.png)

### حداقل اندازهٔ پیش‌فرض

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.flag_outliers(df, "revenue", group_col="category", min_group_size=4)
```

![حداقل اندازهٔ پیش‌فرض](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_flag_outliers_min_group_size_default.png)

</details>

<a id="profile_data"></a>
## `fl.profile_data`

`profile_data(df)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>df · 2 مثال</summary>


### پروفایل داده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.profile_data(df)
```

![پروفایل داده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_profile_data_df_sample.png)

### انواع داده و مقادیر گمشده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.profile_data(pd.DataFrame({"num":[1,None,3],"cat":["a","a",None],"date":pd.to_datetime(["2026-01-01",None,"2026-03-01"])}))
```

![انواع داده و مقادیر گمشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_profile_data_df_missing.png)

</details>

<a id="boxplot_report"></a>
## `fl.boxplot_report`

`boxplot_report(data, value, group=None, *, hue=None, id_col=None, whis=1.5, order=None, hue_order=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>data · 1 مثال</summary>


### مشاهدات منبع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue").summary
```

![مشاهدات منبع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_data_frame.png)

</details>

<details markdown="1">
<summary>value · 1 مثال</summary>


### ستون معیار دیگر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "visits").summary
```

![ستون معیار دیگر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_value_other.png)

</details>

<details markdown="1">
<summary>group · 2 مثال</summary>


### توزیع کلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group=None).summary
```

![توزیع کلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_group_none.png)

### گروه‌بندی براساس دسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category").summary
```

![گروه‌بندی براساس دسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_group_column.png)

</details>

<details markdown="1">
<summary>hue · 2 مثال</summary>


### زیرگروه‌های hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel").summary
```

![زیرگروه‌های hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_column.png)

### بدون زیرگروه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", hue=None).summary
```

![بدون زیرگروه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_none.png)

</details>

<details markdown="1">
<summary>whis · 3 مثال</summary>


### ضریب عددی IQR

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=2).summary
```

![ضریب عددی IQR](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_number.png)

### سبیل‌های صدکی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=(5,95)).summary
```

![سبیل‌های صدکی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_percentiles.png)

### محدودهٔ کامل صدک‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", whis=[0,100]).summary
```

![محدودهٔ کامل صدک‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_whis_list.png)

</details>

<details markdown="1">
<summary>order · 2 مثال</summary>


### ترتیب گروه‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", order=["Electronics","Home"]).summary
```

![ترتیب گروه‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_order_list.png)

### ترتیب عادی گروه‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", order=None).summary
```

![ترتیب عادی گروه‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_order_none.png)

</details>

<details markdown="1">
<summary>hue_order · 2 مثال</summary>


### ترتیب hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel", hue_order=["Store","Online"]).summary
```

![ترتیب hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_order_list.png)

### ترتیب عادی hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab.assign(channel=np.tile(["Online","Store"],30)), "revenue", group="category", hue="channel", hue_order=None).summary
```

![ترتیب عادی hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_hue_order_none.png)

</details>

<details markdown="1">
<summary>id_col · 2 مثال</summary>


### شناسهٔ پرت: None

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", id_col=None).outliers
```

![شناسهٔ پرت: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_id_col_index.png)

### شناسهٔ پرت: "order_id"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, "revenue", group="category", id_col="order_id").outliers
```

![شناسهٔ پرت: "order_id"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplot_report_id_col_named.png)

</details>

<a id="get_boxplot_report"></a>
## `fl.get_boxplot_report`

`get_boxplot_report(ax)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>ax · 2 مثال</summary>


### خواندن آمار باکس متصل‌شده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
ax.fl.setup(data=ab, id_col="order_id")
fl.get_boxplot_report(ax).summary
```

![خواندن آمار باکس متصل‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_boxplot_report_ax_verified.png)

### وضعیت منبع تأییدنشده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
print(fl.get_boxplot_report(ax).status)
```

![وضعیت منبع تأییدنشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_boxplot_report_ax_unbound.png)

</details>

<a id="boxplotreport"></a>
## `fl.BoxplotReport`

`BoxplotReport(summary: pandas.core.frame.DataFrame, outliers: pandas.core.frame.DataFrame, metric: str | None, id_source: str, status: str, group: str | None = None, hue: str | None = None) -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>result · 2 مثال</summary>


### جدول خلاصه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, 'revenue', 'category').summary
```

![جدول خلاصه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_result_summary.png)

### جدول پرت‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.boxplot_report(ab, 'revenue', 'category', id_col='order_id').outliers
```

![جدول پرت‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_result_outliers.png)

</details>

<details markdown="1">
<summary>metric · 1 مثال</summary>


### فیلد گزارش: metric

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.metric)
```

![فیلد گزارش: metric](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_metric_field.png)

</details>

<details markdown="1">
<summary>id_source · 1 مثال</summary>


### فیلد گزارش: id_source

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.id_source)
```

![فیلد گزارش: id_source](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_id_source_field.png)

</details>

<details markdown="1">
<summary>status · 1 مثال</summary>


### فیلد گزارش: status

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.status)
```

![فیلد گزارش: status](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_status_field.png)

</details>

<details markdown="1">
<summary>group · 1 مثال</summary>


### فیلد گزارش: group

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.group)
```

![فیلد گزارش: group](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_group_field.png)

</details>

<details markdown="1">
<summary>hue · 1 مثال</summary>


### فیلد گزارش: hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
print(report.hue)
```

![فیلد گزارش: hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_hue_field.png)

</details>

<details markdown="1">
<summary>summary · 1 مثال</summary>


### فیلد گزارش: summary

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
report.summary
```

![فیلد گزارش: summary](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_summary_actual.png)

</details>

<details markdown="1">
<summary>outliers · 1 مثال</summary>


### فیلد گزارش: outliers

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
report=fl.boxplot_report(ab, "revenue", "category", id_col="order_id")
report.outliers
```

![فیلد گزارش: outliers](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_boxplotreport_outliers_actual.png)

</details>

<a id="important_points"></a>
## `fl.important_points`

`important_points(x: Sequence, y: Sequence, *, kind='line', max_points=6)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>kind · 5 مثال</summary>


### نوع: line

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="line")])
```

![نوع: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_line.png)

### نوع: scatter

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="scatter")])
```

![نوع: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_scatter.png)

### نوع: bar

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="bar")])
```

![نوع: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_bar.png)

### نوع: density

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="density")])
```

![نوع: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_density.png)

### نوع: hist

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,4,2,5,3], kind="hist")])
```

![نوع: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_kind_hist.png)

</details>

<details markdown="1">
<summary>x · 4 مثال</summary>


### ورودی X: list

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5], [2,8,1,7,3])])
```

![ورودی X: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_list.png)

### ورودی X: array

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points(np.array([1,2,3,4,5]), [2,8,1,7,3])])
```

![ورودی X: array](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_array.png)

### ورودی X: series

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points(pd.Series([1,2,3,4,5]), [2,8,1,7,3])])
```

![ورودی X: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_series.png)

### ورودی X: tuple

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
pd.DataFrame([vars(p) for p in fl.important_points((1,2,3,4,5), [2,8,1,7,3])])
```

![ورودی X: tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_x_tuple.png)

</details>

<details markdown="1">
<summary>y · 1 مثال</summary>


### ورودی Y با مقدار گمشده

مقدار گمشده پیوستگی خط را قطع می‌کند.

```python
pd.DataFrame([vars(p) for p in fl.important_points([1,2,3,4,5],[1,np.nan,2,5,3])])
```

![ورودی Y با مقدار گمشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_y_missing.png)

</details>

<details markdown="1">
<summary>max_points · 3 مثال</summary>


### سقف نقاط: 0

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=0))
```

![سقف نقاط: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_0.png)

### سقف نقاط: 2

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=2))
```

![سقف نقاط: 2](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_2.png)

### سقف نقاط: 6

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.important_points([1,2,3,4,5],[1,4,2,5,3], max_points=6))
```

![سقف نقاط: 6](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_important_points_max_points_6.png)

</details>

<a id="point"></a>
## `fl.Point`

`Point(index: int, x: Any, y: Any, reason: str, priority: int) -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fields · 1 مثال</summary>


### فیلدهای رکورد Point

Point رکورد خروجی است؛ ساخت آن نمودار نمی‌کشد.

```python
print(vars(fl.Point(index=0, x="A", y=12, reason="Max", priority=0)))
```

![فیلدهای رکورد Point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_fields_record.png)

</details>

<details markdown="1">
<summary>index · 1 مثال</summary>


### فیلد Point: index

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.index)
```

![فیلد Point: index](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_index_actual.png)

</details>

<details markdown="1">
<summary>x · 1 مثال</summary>


### فیلد Point: x

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.x)
```

![فیلد Point: x](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_x_actual.png)

</details>

<details markdown="1">
<summary>y · 1 مثال</summary>


### فیلد Point: y

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.y)
```

![فیلد Point: y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_y_actual.png)

</details>

<details markdown="1">
<summary>reason · 1 مثال</summary>


### فیلد Point: reason

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.reason)
```

![فیلد Point: reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_reason_actual.png)

</details>

<details markdown="1">
<summary>priority · 1 مثال</summary>


### فیلد Point: priority

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
point=fl.important_points([1,2,3],[2,9,4])[0]
print(point.priority)
```

![فیلد Point: priority](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_point_priority_actual.png)

</details>

<a id="mark"></a>
## `fl.Mark`

`Mark(x: Any, y: Any, label: str, reason: str, priority: int = 0, offset_source: Any = None, display_label: str | None = None, series: str | None = None, color: Any = None, side: str | None = None) -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fields · 1 مثال</summary>


### فیلدهای رکورد Mark

Mark توصیف یک کاندید است، نه دستور رسم؛ offset_source جفت مجموعه و شمارهٔ نقطه برای نقاط پویا است.

```python
print(vars(fl.Mark(x=1, y=12, label="12", reason="Max", priority=0, display_label="12", series="North", color="red", side="up")))
```

![فیلدهای رکورد Mark](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_fields_record.png)

</details>

<details markdown="1">
<summary>x · 1 مثال</summary>


### فیلد Mark: x

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=2, y=12, label="12", reason="Value").x)
```

![فیلد Mark: x](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_x_record.png)

</details>

<details markdown="1">
<summary>y · 1 مثال</summary>


### فیلد Mark: y

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=9, label="12", reason="Value").y)
```

![فیلد Mark: y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_y_record.png)

</details>

<details markdown="1">
<summary>label · 1 مثال</summary>


### فیلد Mark: label

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="Peak: 9", reason="Value").label)
```

![فیلد Mark: label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_label_record.png)

</details>

<details markdown="1">
<summary>reason · 1 مثال</summary>


### فیلد Mark: reason

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Max").reason)
```

![فیلد Mark: reason](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_reason_record.png)

</details>

<details markdown="1">
<summary>priority · 1 مثال</summary>


### فیلد Mark: priority

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", priority=1).priority)
```

![فیلد Mark: priority](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_priority_record.png)

</details>

<details markdown="1">
<summary>display_label · 1 مثال</summary>


### فیلد Mark: display_label

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", display_label="9").display_label)
```

![فیلد Mark: display_label](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_display_label_record.png)

</details>

<details markdown="1">
<summary>series · 1 مثال</summary>


### فیلد Mark: series

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", series="North").series)
```

![فیلد Mark: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_series_record.png)

</details>

<details markdown="1">
<summary>color · 1 مثال</summary>


### فیلد Mark: color

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", color="teal").color)
```

![فیلد Mark: color](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_color_record.png)

</details>

<details markdown="1">
<summary>side · 6 مثال</summary>


### فیلد Mark: side

رکورد به‌تنهایی برچسب رسم نمی‌کند.

```python
print(fl.Mark(x=1, y=12, label="12", reason="Value", side="up").side)
```

![فیلد Mark: side](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_record.png)

### جهت ترجیحی: up

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value",side="up").side)
```

![جهت ترجیحی: up](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_up.png)

### جهت ترجیحی: down

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value",side="down").side)
```

![جهت ترجیحی: down](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_down.png)

### جهت ترجیحی: left

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value",side="left").side)
```

![جهت ترجیحی: left](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_left.png)

### جهت ترجیحی: right

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value",side="right").side)
```

![جهت ترجیحی: right](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_right.png)

### بدون جهت ترجیحی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value",side=None).side)
```

![بدون جهت ترجیحی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_side_none.png)

</details>

<details markdown="1">
<summary>offset_source · 2 مثال</summary>


### بدون منبع پویا

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.Mark(1,12,"12","Value").offset_source)
```

![بدون منبع پویا](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_offset_source_none.png)

### شمارهٔ نقطهٔ پویا

منبع مختصات جفت واقعی (مجموعهٔ نقاط، شماره) است؛ شناسهٔ ردیف نیست.

```python
fig, ax=plt.subplots()
collection=ax.scatter([1,2],[4,5])
mark=fl.Mark(1,4,"4","Value",offset_source=(collection,0))
print(mark.offset_source[1])
```

![شمارهٔ نقطهٔ پویا](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_offset_source_pair.png)

</details>

<a id="format_number"></a>
## `fl.format_number`

`format_number(value, fmt=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>value · 8 مثال</summary>


### عدد صحیح

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(65432))
```

![عدد صحیح](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_integer.png)

### عدد اعشاری

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(12.34567))
```

![عدد اعشاری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_decimal.png)

### عدد کوچک غیرصفر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(0.0000023))
```

![عدد کوچک غیرصفر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_tiny.png)

### مقدار بزرگ

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1e13))
```

![مقدار بزرگ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_big.png)

### مقدار گمشده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(np.nan))
```

![مقدار گمشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_none.png)

### بی‌نهایت

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(np.inf))
```

![بی‌نهایت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_inf.png)

### عدد منفی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(-1200.5))
```

![عدد منفی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_negative.png)

### صفر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(0))
```

![صفر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_value_zero.png)

</details>

<details markdown="1">
<summary>fmt · 5 مثال</summary>


### قالب: None

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1234.567, None))
```

![قالب: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_none.png)

### قالب: ".2f"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1234.567, ".2f"))
```

![قالب: ".2f"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_decimals.png)

### قالب: ",.0f"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1234.567, ",.0f"))
```

![قالب: ",.0f"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_commas.png)

### قالب: ".2e"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1234.567, ".2e"))
```

![قالب: ".2e"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_scientific.png)

### قالب: ".1%"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.format_number(1234.567, ".1%"))
```

![قالب: ".1%"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_format_number_fmt_percent.png)

</details>

<a id="human_fmt"></a>
## `fl.human_fmt`

`human_fmt(value, pos=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>value · 7 مثال</summary>


### مقدار فشرده: zero

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(0))
```

![مقدار فشرده: zero](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_zero.png)

### مقدار فشرده: small

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(123))
```

![مقدار فشرده: small](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_small.png)

### مقدار فشرده: k

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(12000))
```

![مقدار فشرده: k](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_k.png)

### مقدار فشرده: m

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(12000000))
```

![مقدار فشرده: m](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_m.png)

### مقدار فشرده: b

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(12000000000))
```

![مقدار فشرده: b](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_b.png)

### مقدار فشرده: t

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(12000000000000))
```

![مقدار فشرده: t](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_t.png)

### مقدار فشرده: negative

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.human_fmt(-1250000))
```

![مقدار فشرده: negative](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_value_negative.png)

</details>

<details markdown="1">
<summary>pos · 1 مثال</summary>


### موقعیت تیک

pos برای قالب‌دهندهٔ تیک پذیرفته می‌شود و متن مقدار را تغییر نمی‌دهد.

```python
print(fl.human_fmt(12000, pos=3))
```

![موقعیت تیک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_human_fmt_pos_tick.png)

</details>

<a id="palette"></a>
## `fl.PALETTE`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>value · 1 مثال</summary>


### پالت پیش‌فرض همراه بسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.PALETTE)
```

![پالت پیش‌فرض همراه بسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_palette_value_colors.png)

</details>

<a id="label_bars"></a>
## `fl.label_bars`

`label_bars(ax, fmt=None, pct=False, hide_zero=True, label_type='edge', fontsize=9, padding=3, expand=0.14, *, max_labels=14, highlight=True)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fmt · 2 مثال</summary>


### قالب پیش‌فرض عدد

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fmt=None)
```

![قالب پیش‌فرض عدد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fmt_default.png)

### قالب عددی پایتون

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fmt=",.1f")
```

![قالب عددی پایتون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fmt_custom.png)

</details>

<details markdown="1">
<summary>fontsize · 1 مثال</summary>


### برچسب درشت‌تر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, fontsize=13)
```

![برچسب درشت‌تر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_fontsize_large.png)

</details>

<details markdown="1">
<summary>max_labels · 2 مثال</summary>


### محدودکردن برچسب‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, max_labels=2)
```

![محدودکردن برچسب‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_max_labels_limited.png)

### بدون برچسب

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, max_labels=0)
```

![بدون برچسب](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_max_labels_zero.png)

</details>

<details markdown="1">
<summary>highlight · 2 مثال</summary>


### برجسته‌سازی کمینه و بیشینه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, highlight=True)
```

![برجسته‌سازی کمینه و بیشینه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_highlight_true.png)

### مقادیر یکدست

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, highlight=False)
```

![مقادیر یکدست](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_highlight_false.png)

</details>

<details markdown="1">
<summary>label_type · 2 مثال</summary>


### برچسب لبه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="edge")
```

![برچسب لبه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_label_type_edge.png)

### برچسب وسط ستون

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="center")
```

![برچسب وسط ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_label_type_center.png)

</details>

<details markdown="1">
<summary>expand · 1 مثال</summary>


### پارامتر سازگاری expand

در ۰٫۴٫۲ این آرگومان پذیرفته می‌شود اما اثری ندارد؛ موتور جای‌گذاری فضا را تنظیم می‌کند.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, expand=.3)
```

![پارامتر سازگاری expand](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_expand_compat.png)

</details>

<details markdown="1">
<summary>pct · 2 مثال</summary>


### متن درصد: True

مقادیر از قبل در واحد ۰ تا ۱۰۰ هستند؛ این گزینه علامت درصد اضافه می‌کند، نه محاسبهٔ سهم.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[20,30,50])
fl.label_bars(ax, pct=True)
```

![متن درصد: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_pct_true.png)

### متن درصد: False

مقادیر از قبل در واحد ۰ تا ۱۰۰ هستند؛ این گزینه علامت درصد اضافه می‌کند، نه محاسبهٔ سهم.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[20,30,50])
fl.label_bars(ax, pct=False)
```

![متن درصد: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_pct_false.png)

</details>

<details markdown="1">
<summary>hide_zero · 2 مثال</summary>


### پنهان‌کردن صفر: True

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[12,0,20])
fl.label_bars(ax, hide_zero=True)
```

![پنهان‌کردن صفر: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_hide_zero_true.png)

### پنهان‌کردن صفر: False

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, ax = plt.subplots()
ax.bar(["A","B","C"],[12,0,20])
fl.label_bars(ax, hide_zero=False)
```

![پنهان‌کردن صفر: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_hide_zero_false.png)

</details>

<details markdown="1">
<summary>padding · 1 مثال</summary>


### فاصلهٔ برچسب وسط ستون

فاصله در حالت وسط به رسم بومی داده می‌شود؛ در حالت edge در ۰٫۴٫۲ استفاده نمی‌شود.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.label_bars(ax, label_type="center", padding=12)
```

![فاصلهٔ برچسب وسط ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_padding_center.png)

</details>

<details markdown="1">
<summary>ax · 1 مثال</summary>


### ستون‌های افقی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.label_bars(ax)
```

![ستون‌های افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_label_bars_ax_horizontal.png)

</details>

<a id="style_ax"></a>
## `fl.style_ax`

`style_ax(ax, title=None, subtitle=None, xlabel=None, ylabel=None, source=None, compact_y=False, compact_x=False, rotate_x=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>title · 1 مثال</summary>


### عنوان

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, title="Revenue by category")
```

![عنوان](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_title_text.png)

</details>

<details markdown="1">
<summary>subtitle · 1 مثال</summary>


### زیرعنوان

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, subtitle="Mean revenue per order")
```

![زیرعنوان](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_subtitle_text.png)

</details>

<details markdown="1">
<summary>xlabel · 1 مثال</summary>


### عنوان محور X

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, xlabel="Product category")
```

![عنوان محور X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_xlabel_text.png)

</details>

<details markdown="1">
<summary>ylabel · 1 مثال</summary>


### عنوان محور Y

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, ylabel="Mean revenue")
```

![عنوان محور Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_ylabel_text.png)

</details>

<details markdown="1">
<summary>source · 1 مثال</summary>


### پاورقی منبع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, source="ERP 2026")
```

![پاورقی منبع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_source_text.png)

</details>

<details markdown="1">
<summary>rotate_x · 2 مثال</summary>


### چرخش برچسب‌های محور

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, rotate_x=35)
```

![چرخش برچسب‌های محور](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_rotate_x_degrees.png)

### حفظ چرخش اصلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, rotate_x=None)
```

![حفظ چرخش اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_rotate_x_none.png)

</details>

<details markdown="1">
<summary>compact_y · 2 مثال</summary>


### مقادیر فشردهٔ Y

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=True)
```

![مقادیر فشردهٔ Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_y_true.png)

### حفظ قالب Y

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax, compact_y=False)
```

![حفظ قالب Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_y_false.png)

</details>

<details markdown="1">
<summary>compact_x · 2 مثال</summary>


### فشرده‌سازی X: True

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.style_ax(ax, compact_x=True)
```

![فشرده‌سازی X: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_x_true.png)

### فشرده‌سازی X: False

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.barplot(data=df,y="category",x="revenue",errorbar=None)
fl.style_ax(ax, compact_x=False)
```

![فشرده‌سازی X: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_compact_x_false.png)

</details>

<details markdown="1">
<summary>ax · 1 مثال</summary>


### تنظیم محور بومی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.style_ax(ax)
```

![تنظیم محور بومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_ax_ax_axis.png)

</details>

<a id="add_refline"></a>
## `fl.add_refline`

`add_refline(ax, value, axis='y', label=None, color=None, ls='--', lw=1.3, *, show_value=True)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>label · 2 مثال</summary>


### برچسب عددی پیش‌فرض

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label=None)
```

![برچسب عددی پیش‌فرض](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_label_none.png)

### نام هدف

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target")
```

![نام هدف](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_label_text.png)

</details>

<details markdown="1">
<summary>color · 4 مثال</summary>


### رنگ تأکیدی تم

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color=None)
```

![رنگ تأکیدی تم](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_default.png)

### رنگ نام‌دار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color="green")
```

![رنگ نام‌دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_name.png)

### رنگ HEX

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color="#8c52a2")
```

![رنگ HEX](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_hex.png)

### تاپل RGB

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, color=(.2,.3,.7))
```

![تاپل RGB](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_color_rgb.png)

</details>

<details markdown="1">
<summary>ls · 5 مثال</summary>


### خط پیوسته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="-")
```

![خط پیوسته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_solid.png)

### خط‌چین

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="--")
```

![خط‌چین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dash.png)

### نقطه‌چین

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls=":")
```

![نقطه‌چین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dot.png)

### خط‌نقطه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls="-.")
```

![خط‌نقطه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_dashdot.png)

### الگوی خط‌چین سفارشی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, ls=(0,(5,2,1,2)))
```

![الگوی خط‌چین سفارشی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ls_tuple.png)

</details>

<details markdown="1">
<summary>lw · 1 مثال</summary>


### خط مرجع ضخیم‌تر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, lw=3)
```

![خط مرجع ضخیم‌تر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_lw_wide.png)

</details>

<details markdown="1">
<summary>show_value · 2 مثال</summary>


### عنوان و مقدار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target", show_value=True)
```

![عنوان و مقدار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_show_value_true.png)

### عنوان بدون مقدار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, label="Target", show_value=False)
```

![عنوان بدون مقدار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_show_value_false.png)

</details>

<details markdown="1">
<summary>ax · 1 مثال</summary>


### افزودن هدف به محور

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000)
```

![افزودن هدف به محور](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_ax_axis.png)

</details>

<details markdown="1">
<summary>value · 2 مثال</summary>


### عدد هدف ثابت

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000)
```

![عدد هدف ثابت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_value_number.png)

### تاریخ رویداد

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.add_refline(ax, pd.Timestamp("2026-06-01"), axis="x", label="Launch")
```

![تاریخ رویداد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_value_date.png)

</details>

<details markdown="1">
<summary>axis · 2 مثال</summary>


### خط مرجع افقی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.add_refline(ax, 65000, axis="y")
```

![خط مرجع افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_axis_y.png)

### خط مرجع عمودی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.add_refline(ax, 65000, axis="x")
```

![خط مرجع عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_add_refline_axis_x.png)

</details>

<a id="annotate"></a>
## `fl.annotate`

`annotate(ax, kind='line', *, max_labels=12, fmt=None, stat=None, horizontal=False, hist_multiple=None, highlight_mode='auto')`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>kind · 11 مثال</summary>


### نوع نمودار: bar

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar")
```

![نوع نمودار: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_bar.png)

### نوع نمودار: count

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.countplot(data=df, x="category")
fl.annotate(ax, kind="count")
```

![نوع نمودار: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_count.png)

### نوع نمودار: hist

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.annotate(ax, kind="hist")
```

![نوع نمودار: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_hist.png)

### نوع نمودار: line

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, kind="line")
```

![نوع نمودار: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_line.png)

### نوع نمودار: density

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.annotate(ax, kind="density")
```

![نوع نمودار: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_density.png)

### نوع نمودار: point

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="point")
```

![نوع نمودار: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_point.png)

### نوع نمودار: scatter

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter")
```

![نوع نمودار: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_scatter.png)

### نوع نمودار: categorical

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
fl.annotate(ax, kind="categorical")
```

![نوع نمودار: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_categorical.png)

### نوع نمودار: box

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fl.annotate(ax, kind="box")
```

![نوع نمودار: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_box.png)

### نوع نمودار: heatmap

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
fl.annotate(ax, kind="heatmap")
```

![نوع نمودار: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_heatmap.png)

### نوع نمودار: ecdf

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.ecdfplot(data=df, x="revenue")
fl.annotate(ax, kind="ecdf")
```

![نوع نمودار: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_kind_ecdf.png)

</details>

<details markdown="1">
<summary>ax · 1 مثال</summary>


### مارکر خط بومی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
```

![مارکر خط بومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_ax_native.png)

</details>

<details markdown="1">
<summary>max_labels · 3 مثال</summary>


### سقف برچسب: 0

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=0)
```

![سقف برچسب: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_0.png)

### سقف برچسب: 3

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=3)
```

![سقف برچسب: 3](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_3.png)

### سقف برچسب: 12

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax, max_labels=12)
```

![سقف برچسب: 12](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_max_labels_12.png)

</details>

<details markdown="1">
<summary>highlight_mode · 3 مثال</summary>


### حالت مارکر: auto

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="auto")
```

![حالت مارکر: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_auto.png)

### حالت مارکر: focus

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="focus")
```

![حالت مارکر: focus](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_focus.png)

### حالت مارکر: detail

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.annotate(ax, kind="scatter", highlight_mode="detail")
```

![حالت مارکر: detail](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_highlight_mode_detail.png)

</details>

<details markdown="1">
<summary>fmt · 2 مثال</summary>


### قالب عدد برچسب

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar", fmt=",.1f")
```

![قالب عدد برچسب](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_fmt_custom.png)

### قالب خودکار برچسب

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.annotate(ax, kind="bar", fmt=None)
```

![قالب خودکار برچسب](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_fmt_none.png)

</details>

<details markdown="1">
<summary>stat · 9 مثال</summary>


### آمار هیستوگرام: count

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="count")
fl.annotate(ax, kind="hist", stat="count")
```

![آمار هیستوگرام: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_count.png)

### آمار هیستوگرام: frequency

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="frequency")
fl.annotate(ax, kind="hist", stat="frequency")
```

![آمار هیستوگرام: frequency](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_frequency.png)

### آمار هیستوگرام: density

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="density")
fl.annotate(ax, kind="hist", stat="density")
```

![آمار هیستوگرام: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_density.png)

### آمار هیستوگرام: probability

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="probability")
fl.annotate(ax, kind="hist", stat="probability")
```

![آمار هیستوگرام: probability](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_probability.png)

### آمار هیستوگرام: proportion

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="proportion")
fl.annotate(ax, kind="hist", stat="proportion")
```

![آمار هیستوگرام: proportion](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_proportion.png)

### آمار هیستوگرام: percent

نوع آمار هیستوگرام اصلی را دقیق وارد کن؛ annotate ارتفاع ستون‌ها را تغییر نمی‌دهد.

```python
ax=sns.histplot(data=df,x="revenue",bins=8,stat="percent")
fl.annotate(ax, kind="hist", stat="percent")
```

![آمار هیستوگرام: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_hist_percent.png)

### آمار ECDF: proportion

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="proportion")
fl.annotate(ax, kind="ecdf", stat="proportion")
```

![آمار ECDF: proportion](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_proportion.png)

### آمار ECDF: percent

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="percent")
fl.annotate(ax, kind="ecdf", stat="percent")
```

![آمار ECDF: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_percent.png)

### آمار ECDF: count

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.ecdfplot(data=df,x="revenue",stat="count")
fl.annotate(ax, kind="ecdf", stat="count")
```

![آمار ECDF: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_stat_ecdf_count.png)

</details>

<details markdown="1">
<summary>hist_multiple · 5 مثال</summary>


### حالت گروهی هیستوگرام: layer

هندسه را هیستوگرام بومی تعیین می‌کند؛ تابع حالت stack را جداگانه تشخیص می‌دهد.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="layer")
fl.annotate(ax, kind="hist", hist_multiple="layer")
```

![حالت گروهی هیستوگرام: layer](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_layer.png)

### حالت گروهی هیستوگرام: dodge

هندسه را هیستوگرام بومی تعیین می‌کند؛ تابع حالت stack را جداگانه تشخیص می‌دهد.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="dodge")
fl.annotate(ax, kind="hist", hist_multiple="dodge")
```

![حالت گروهی هیستوگرام: dodge](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_dodge.png)

### حالت گروهی هیستوگرام: stack

هندسه را هیستوگرام بومی تعیین می‌کند؛ تابع حالت stack را جداگانه تشخیص می‌دهد.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="stack")
fl.annotate(ax, kind="hist", hist_multiple="stack")
```

![حالت گروهی هیستوگرام: stack](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_stack.png)

### حالت گروهی هیستوگرام: fill

هندسه را هیستوگرام بومی تعیین می‌کند؛ تابع حالت stack را جداگانه تشخیص می‌دهد.

```python
ax=sns.histplot(data=ab,x="revenue",hue="category",bins=8,multiple="fill")
fl.annotate(ax, kind="hist", hist_multiple="fill")
```

![حالت گروهی هیستوگرام: fill](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_fill.png)

### هیستوگرام تکی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.annotate(ax, kind="hist", hist_multiple=None)
```

![هیستوگرام تکی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_hist_multiple_none.png)

</details>

<details markdown="1">
<summary>horizontal · 2 مثال</summary>


### چگالی افقی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax=sns.kdeplot(data=df,y="revenue")
fl.annotate(ax, kind="density", horizontal=True)
```

![چگالی افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_horizontal_true.png)

### چگالی عمودی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.annotate(ax, kind="density", horizontal=False)
```

![چگالی عمودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_annotate_horizontal_false.png)

</details>

<a id="get_marks"></a>
## `fl.get_marks`

`get_marks(ax)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>ax · 2 مثال</summary>


### بررسی برچسب‌های رسم‌شده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
ax.figure.canvas.draw()
fl.get_marks(ax)
```

![بررسی برچسب‌های رسم‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_marks_ax_drawn.png)

### قبل از اولین رندر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
fl.get_marks(ax)
```

![قبل از اولین رندر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_marks_ax_undrawn.png)

</details>

<a id="get_chart_report"></a>
## `fl.get_chart_report`

`get_chart_report(ax)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>ax · 2 مثال</summary>


### بررسی برچسب‌های رسم‌شده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
ax.figure.canvas.draw()
fl.get_chart_report(ax)
```

![بررسی برچسب‌های رسم‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_chart_report_ax_drawn.png)

### قبل از اولین رندر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.annotate(ax)
fl.get_chart_report(ax)
```

![قبل از اولین رندر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_chart_report_ax_undrawn.png)

</details>

<a id="insights"></a>
## `fl.insights`

`insights(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure) -> farinam_lab.insight_report.InsightReport`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>ax_or_fig · 2 مثال</summary>


### بینش محور

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_markdown())
```

![بینش محور](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insights_ax_or_fig_axis.png)

### بینش کل شکل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=plt.subplots(1,2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=axes[0]).fl.setup()
sns.histplot(data=df,x="revenue",ax=axes[1]).fl.setup()
print(fl.insights(fig).to_markdown())
```

![بینش کل شکل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insights_ax_or_fig_figure.png)

</details>

<a id="insightreport"></a>
## `fl.InsightReport`

`InsightReport(panels: list[dict[str, typing.Any]]) -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>panels · 2 مثال</summary>


### دیکشنری ساختاریافته

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_dict()['panels'][0]['rendered'])
```

![دیکشنری ساختاریافته](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insightreport_panels_dict.png)

### گزارش Markdown

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
print(fl.insights(ax).to_markdown())
```

![گزارش Markdown](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_insightreport_panels_markdown.png)

</details>

<a id="configure_layout"></a>
## `fl.configure_layout`

`configure_layout(**changes)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>min_width · 1 مثال</summary>


### تنظیم min_width

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(min_width=6.5), 'min_width'))
```

![تنظیم min_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_min_width_configured.png)

</details>

<details markdown="1">
<summary>max_width · 1 مثال</summary>


### تنظیم max_width

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(max_width=9), 'max_width'))
```

![تنظیم max_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_width_configured.png)

</details>

<details markdown="1">
<summary>min_height · 1 مثال</summary>


### تنظیم min_height

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(min_height=4.8), 'min_height'))
```

![تنظیم min_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_min_height_configured.png)

</details>

<details markdown="1">
<summary>max_height · 1 مثال</summary>


### تنظیم max_height

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(max_height=8), 'max_height'))
```

![تنظیم max_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_height_configured.png)

</details>

<details markdown="1">
<summary>base_height · 1 مثال</summary>


### تنظیم base_height

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(base_height=5.2), 'base_height'))
```

![تنظیم base_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_base_height_configured.png)

</details>

<details markdown="1">
<summary>category_space · 1 مثال</summary>


### تنظیم category_space

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(category_space=0.8), 'category_space'))
```

![تنظیم category_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_category_space_configured.png)

</details>

<details markdown="1">
<summary>label_space · 1 مثال</summary>


### تنظیم label_space

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(label_space=0.11), 'label_space'))
```

![تنظیم label_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_label_space_configured.png)

</details>

<details markdown="1">
<summary>tick_char_inches · 1 مثال</summary>


### تنظیم tick_char_inches

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(tick_char_inches=0.11), 'tick_char_inches'))
```

![تنظیم tick_char_inches](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_tick_char_inches_configured.png)

</details>

<details markdown="1">
<summary>dense_tick_angle · 1 مثال</summary>


### تنظیم dense_tick_angle

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(dense_tick_angle=30), 'dense_tick_angle'))
```

![تنظیم dense_tick_angle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_dense_tick_angle_configured.png)

</details>

<details markdown="1">
<summary>legend_space · 1 مثال</summary>


### تنظیم legend_space

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(legend_space=0.4), 'legend_space'))
```

![تنظیم legend_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_legend_space_configured.png)

</details>

<details markdown="1">
<summary>facet_gap · 1 مثال</summary>


### تنظیم facet_gap

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(facet_gap=0.6), 'facet_gap'))
```

![تنظیم facet_gap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_facet_gap_configured.png)

</details>

<details markdown="1">
<summary>plotly_pixels_per_inch · 1 مثال</summary>


### تنظیم plotly_pixels_per_inch

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(plotly_pixels_per_inch=110), 'plotly_pixels_per_inch'))
```

![تنظیم plotly_pixels_per_inch](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_plotly_pixels_per_inch_configured.png)

</details>

<details markdown="1">
<summary>box_width · 1 مثال</summary>


### تنظیم box_width

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(box_width=0.35), 'box_width'))
```

![تنظیم box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_box_width_configured.png)

</details>

<details markdown="1">
<summary>grouped_box_width · 1 مثال</summary>


### تنظیم grouped_box_width

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(grouped_box_width=0.5), 'grouped_box_width'))
```

![تنظیم grouped_box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_grouped_box_width_configured.png)

</details>

<details markdown="1">
<summary>max_inline_vector_points · 1 مثال</summary>


### تنظیم max_inline_vector_points

مقدار چاپ‌شده سیاست فعال است. فقط مسیرهای مرتبط با آن ویژگی از تنظیم استفاده می‌کنند.

```python
print(getattr(fl.configure_layout(max_inline_vector_points=3000), 'max_inline_vector_points'))
```

![تنظیم max_inline_vector_points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_max_inline_vector_points_configured.png)

</details>

<details markdown="1">
<summary>changes · 1 مثال</summary>


### دیکشنری تنظیمات

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.configure_layout(**{"base_height":5.4}).base_height)
```

![دیکشنری تنظیمات](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_configure_layout_changes_mapping.png)

</details>

<a id="layoutpolicy"></a>
## `fl.LayoutPolicy`

`LayoutPolicy(min_width: float = 5.2, max_width: float = 12.5, min_height: float = 3.8, max_height: float = 10.0, base_height: float = 4.65, category_space: float = 0.52, label_space: float = 0.065, tick_char_inches: float = 0.075, dense_tick_angle: float = 45.0, legend_space: float = 0.2, facet_gap: float = 0.35, plotly_pixels_per_inch: float = 92.0, box_width: float = 0.56, grouped_box_width: float = 0.72, max_inline_vector_points: float = 8000) -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>min_width · 1 مثال</summary>


### ساخت مقدار: min_width

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(min_width=6.5).min_width)
```

![ساخت مقدار: min_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_min_width_construct.png)

</details>

<details markdown="1">
<summary>max_width · 1 مثال</summary>


### ساخت مقدار: max_width

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(max_width=9).max_width)
```

![ساخت مقدار: max_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_width_construct.png)

</details>

<details markdown="1">
<summary>min_height · 1 مثال</summary>


### ساخت مقدار: min_height

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(min_height=4.8).min_height)
```

![ساخت مقدار: min_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_min_height_construct.png)

</details>

<details markdown="1">
<summary>max_height · 1 مثال</summary>


### ساخت مقدار: max_height

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(max_height=8).max_height)
```

![ساخت مقدار: max_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_height_construct.png)

</details>

<details markdown="1">
<summary>base_height · 1 مثال</summary>


### ساخت مقدار: base_height

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(base_height=5.2).base_height)
```

![ساخت مقدار: base_height](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_base_height_construct.png)

</details>

<details markdown="1">
<summary>category_space · 1 مثال</summary>


### ساخت مقدار: category_space

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(category_space=0.8).category_space)
```

![ساخت مقدار: category_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_category_space_construct.png)

</details>

<details markdown="1">
<summary>label_space · 1 مثال</summary>


### ساخت مقدار: label_space

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(label_space=0.11).label_space)
```

![ساخت مقدار: label_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_label_space_construct.png)

</details>

<details markdown="1">
<summary>tick_char_inches · 1 مثال</summary>


### ساخت مقدار: tick_char_inches

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(tick_char_inches=0.11).tick_char_inches)
```

![ساخت مقدار: tick_char_inches](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_tick_char_inches_construct.png)

</details>

<details markdown="1">
<summary>dense_tick_angle · 1 مثال</summary>


### ساخت مقدار: dense_tick_angle

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(dense_tick_angle=30).dense_tick_angle)
```

![ساخت مقدار: dense_tick_angle](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_dense_tick_angle_construct.png)

</details>

<details markdown="1">
<summary>legend_space · 1 مثال</summary>


### ساخت مقدار: legend_space

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(legend_space=0.4).legend_space)
```

![ساخت مقدار: legend_space](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_legend_space_construct.png)

</details>

<details markdown="1">
<summary>facet_gap · 1 مثال</summary>


### ساخت مقدار: facet_gap

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(facet_gap=0.6).facet_gap)
```

![ساخت مقدار: facet_gap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_facet_gap_construct.png)

</details>

<details markdown="1">
<summary>plotly_pixels_per_inch · 1 مثال</summary>


### ساخت مقدار: plotly_pixels_per_inch

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(plotly_pixels_per_inch=110).plotly_pixels_per_inch)
```

![ساخت مقدار: plotly_pixels_per_inch](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_plotly_pixels_per_inch_construct.png)

</details>

<details markdown="1">
<summary>box_width · 1 مثال</summary>


### ساخت مقدار: box_width

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(box_width=0.35).box_width)
```

![ساخت مقدار: box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_box_width_construct.png)

</details>

<details markdown="1">
<summary>grouped_box_width · 1 مثال</summary>


### ساخت مقدار: grouped_box_width

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(grouped_box_width=0.5).grouped_box_width)
```

![ساخت مقدار: grouped_box_width](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_grouped_box_width_construct.png)

</details>

<details markdown="1">
<summary>max_inline_vector_points · 1 مثال</summary>


### ساخت مقدار: max_inline_vector_points

ساخت شیء ثابت سیاست آن را فعال نمی‌کند؛ برای اعمال از configure_layout استفاده کن.

```python
print(fl.LayoutPolicy(max_inline_vector_points=3000).max_inline_vector_points)
```

![ساخت مقدار: max_inline_vector_points](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_layoutpolicy_max_inline_vector_points_construct.png)

</details>

<a id="get_layout_policy"></a>
## `fl.get_layout_policy`

`get_layout_policy()`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>state · 1 مثال</summary>


### خواندن تنظیم فعال

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
print(fl.get_layout_policy())
```

![خواندن تنظیم فعال](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_layout_policy_state_current.png)

</details>

<a id="reset_layout_policy"></a>
## `fl.reset_layout_policy`

`reset_layout_policy()`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>state · 1 مثال</summary>


### بازگردانی ابعاد پیش‌فرض

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.configure_layout(base_height=6)
print(fl.reset_layout_policy().base_height)
```

![بازگردانی ابعاد پیش‌فرض](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_layout_policy_state_reset.png)

</details>

<a id="content_size"></a>
## `fl.content_size`

`content_size(kind='line', *, x_categories=0, y_categories=0, x_label_chars=0, y_label_chars=0, series=1, rows=1, cols=1)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>kind · 24 مثال</summary>


### ابعاد پیشنهادی: line

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="line"))
```

![ابعاد پیشنهادی: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_line.png)

### ابعاد پیشنهادی: point

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="point"))
```

![ابعاد پیشنهادی: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_point.png)

### ابعاد پیشنهادی: bar

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="bar"))
```

![ابعاد پیشنهادی: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_bar.png)

### ابعاد پیشنهادی: count

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="count"))
```

![ابعاد پیشنهادی: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_count.png)

### ابعاد پیشنهادی: box

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="box"))
```

![ابعاد پیشنهادی: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_box.png)

### ابعاد پیشنهادی: scatter

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="scatter"))
```

![ابعاد پیشنهادی: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter.png)

### ابعاد پیشنهادی: categorical

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="categorical"))
```

![ابعاد پیشنهادی: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_categorical.png)

### ابعاد پیشنهادی: hist

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="hist"))
```

![ابعاد پیشنهادی: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_hist.png)

### ابعاد پیشنهادی: density

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="density"))
```

![ابعاد پیشنهادی: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_density.png)

### ابعاد پیشنهادی: ecdf

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="ecdf"))
```

![ابعاد پیشنهادی: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_ecdf.png)

### ابعاد پیشنهادی: heatmap

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="heatmap"))
```

![ابعاد پیشنهادی: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_heatmap.png)

### ابعاد پیشنهادی: pie

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="pie"))
```

![ابعاد پیشنهادی: pie](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_pie.png)

### ابعاد پیشنهادی: violin

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="violin"))
```

![ابعاد پیشنهادی: violin](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_violin.png)

### ابعاد پیشنهادی: funnel

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="funnel"))
```

![ابعاد پیشنهادی: funnel](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_funnel.png)

### ابعاد پیشنهادی: area

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="area"))
```

![ابعاد پیشنهادی: area](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_area.png)

### ابعاد پیشنهادی: scatter_3d

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="scatter_3d"))
```

![ابعاد پیشنهادی: scatter_3d](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter_3d.png)

### ابعاد پیشنهادی: scatter_matrix

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="scatter_matrix"))
```

![ابعاد پیشنهادی: scatter_matrix](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_scatter_matrix.png)

### ابعاد پیشنهادی: joint

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="joint"))
```

![ابعاد پیشنهادی: joint](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_joint.png)

### ابعاد پیشنهادی: rug

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="rug"))
```

![ابعاد پیشنهادی: rug](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_rug.png)

### ابعاد پیشنهادی: boxen

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="boxen"))
```

![ابعاد پیشنهادی: boxen](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_boxen.png)

### ابعاد پیشنهادی: image

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="image"))
```

![ابعاد پیشنهادی: image](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_image.png)

### ابعاد پیشنهادی: stack

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="stack"))
```

![ابعاد پیشنهادی: stack](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_stack.png)

### ابعاد پیشنهادی: hexbin

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="hexbin"))
```

![ابعاد پیشنهادی: hexbin](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_hexbin.png)

### ابعاد پیشنهادی: unknown

خروجی جفت (عرض، ارتفاع) برحسب اینچ است؛ نوع ناشناخته از حالت عمومی استفاده می‌کند.

```python
print(fl.content_size(kind="unknown"))
```

![ابعاد پیشنهادی: unknown](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_kind_unknown.png)

</details>

<details markdown="1">
<summary>x_categories · 1 مثال</summary>


### ورودی ابعاد: x_categories

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", x_categories=18))
```

![ورودی ابعاد: x_categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_x_categories_changed.png)

</details>

<details markdown="1">
<summary>y_categories · 1 مثال</summary>


### ورودی ابعاد: y_categories

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", y_categories=15))
```

![ورودی ابعاد: y_categories](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_y_categories_changed.png)

</details>

<details markdown="1">
<summary>x_label_chars · 1 مثال</summary>


### ورودی ابعاد: x_label_chars

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", x_label_chars=45))
```

![ورودی ابعاد: x_label_chars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_x_label_chars_changed.png)

</details>

<details markdown="1">
<summary>y_label_chars · 1 مثال</summary>


### ورودی ابعاد: y_label_chars

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", y_label_chars=45))
```

![ورودی ابعاد: y_label_chars](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_y_label_chars_changed.png)

</details>

<details markdown="1">
<summary>series · 1 مثال</summary>


### ورودی ابعاد: series

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", series=8))
```

![ورودی ابعاد: series](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_series_changed.png)

</details>

<details markdown="1">
<summary>rows · 1 مثال</summary>


### ورودی ابعاد: rows

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", rows=3))
```

![ورودی ابعاد: rows](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_rows_changed.png)

</details>

<details markdown="1">
<summary>cols · 1 مثال</summary>


### ورودی ابعاد: cols

فقط یک کمیت محتوایی را تغییر بده؛ ابعاد خروجی با سیاست چیدمان محدود می‌شوند.

```python
print(fl.content_size("bar", cols=3))
```

![ورودی ابعاد: cols](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_content_size_cols_changed.png)

</details>

<a id="make_grid"></a>
## `fl.make_grid`

`make_grid(nrows=1, ncols=1, figsize=None, **kwargs)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>nrows · 1 مثال</summary>


### دو سطر

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(nrows=2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![دو سطر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_nrows_two.png)

</details>

<details markdown="1">
<summary>ncols · 1 مثال</summary>


### دو ستون

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(ncols=2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![دو ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_ncols_two.png)

</details>

<details markdown="1">
<summary>figsize · 2 مثال</summary>


### ابعاد خودکار

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(figsize=None)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![ابعاد خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_figsize_auto.png)

### ابعاد صریح

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(figsize=(9,3.8))
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![ابعاد صریح](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_figsize_tuple.png)

</details>

<details markdown="1">
<summary>kwargs · 4 مثال</summary>


### آرایهٔ دوبعدی محور

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(nrows=1,ncols=1,squeeze=False)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0,0])
```

![آرایهٔ دوبعدی محور](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_squeeze.png)

### محور X مشترک

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(ncols=2,sharex=True)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![محور X مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_sharex.png)

### محور Y مشترک

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(ncols=2,sharey=True)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
```

![محور Y مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_sharey.png)

### چیدمان tight بومی

آرگومان‌های اضافه به matplotlib.pyplot.subplots منتقل می‌شوند؛ گزینهٔ اختصاصی Farinam نیستند.

```python
fig, axes=fl.make_grid(layout='tight')
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes)
```

![چیدمان tight بومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_make_grid_kwargs_layout.png)

</details>

<a id="share_legend"></a>
## `fl.share_legend`

`share_legend(fig, loc='outside lower center', ncols=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fig · 1 مثال</summary>


### یک راهنمای مشترک

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig)
```

![یک راهنمای مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_fig_figure.png)

</details>

<details markdown="1">
<summary>loc · 3 مثال</summary>


### راهنما زیر نمودار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="outside lower center")
```

![راهنما زیر نمودار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_lower.png)

### راهنما بالای نمودار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="outside upper center")
```

![راهنما بالای نمودار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_upper.png)

### موقعیت بومی راهنما

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, loc="upper right")
```

![موقعیت بومی راهنما](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_loc_inside.png)

</details>

<details markdown="1">
<summary>ncols · 3 مثال</summary>


### راهنمای یک‌ستونی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=1)
```

![راهنمای یک‌ستونی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_one.png)

### راهنمای دوستونی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=2)
```

![راهنمای دوستونی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_two.png)

### ستون‌های خودکار راهنما

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, axes=fl.make_grid(1,2)
for a in axes:
    sns.barplot(data=grouped,x="category",y="revenue",hue="year",errorbar=None,ax=a)
fl.share_legend(fig, ncols=None)
```

![ستون‌های خودکار راهنما](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_share_legend_ncols_auto.png)

</details>

<a id="clean_pairplot"></a>
## `fl.clean_pairplot`

`clean_pairplot(df, vars=None, hue=None, corner=True, **kwargs)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>df · 1 مثال</summary>


### دادهٔ ورودی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab)
```

![دادهٔ ورودی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_df_frame.png)

</details>

<details markdown="1">
<summary>vars · 3 مثال</summary>


### ستون‌های عددی خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, vars=None)
```

![ستون‌های عددی خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_auto.png)

### انتخاب ستون‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, vars=["revenue","visits"])
```

![انتخاب ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_list.png)

### تاپل ستون‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, vars=("visits","revenue"))
```

![تاپل ستون‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_vars_tuple.png)

</details>

<details markdown="1">
<summary>hue · 2 مثال</summary>


### گروه‌بندی با hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, hue="category")
```

![گروه‌بندی با hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_hue_category.png)

### بدون hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, hue=None)
```

![بدون hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_hue_none.png)

</details>

<details markdown="1">
<summary>corner · 2 مثال</summary>


### مثلث پایین

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, corner=True)
```

![مثلث پایین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_corner_true.png)

### ماتریس جفتی کامل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, corner=False)
```

![ماتریس جفتی کامل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_corner_false.png)

</details>

<details markdown="1">
<summary>kwargs · 2 مثال</summary>


### قطر چگالی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, diag_kind="kde")
```

![قطر چگالی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_kwargs_diag.png)

### ارتفاع پنل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.clean_pairplot(ab, height=2.1)
```

![ارتفاع پنل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_clean_pairplot_kwargs_height.png)

</details>

<a id="show"></a>
## `fl.show`

`show(data: pandas.core.frame.DataFrame, x=None, y=None, hue=None, **options)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>data · 2 مثال</summary>


### نمای کلی خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df[["category","revenue","visits"]])
```

![نمای کلی خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_data_overview.png)

### نمای کلی با دادهٔ گمشده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df[["category","revenue","visits"]].assign(visits=df.visits.mask(df.index<8)))
```

![نمای کلی با دادهٔ گمشده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_data_missing.png)

</details>

<details markdown="1">
<summary>x · 7 مثال</summary>


### X عددی ← هیستوگرام

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="revenue")
```

![X عددی ← هیستوگرام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_numeric.png)

### X دسته‌ای ← شمارش

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="category")
```

![X دسته‌ای ← شمارش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_category.png)

### تاریخ و عدد ← خط

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(trend, x="date", y="sales_k")
```

![تاریخ و عدد ← خط](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_datetime.png)

### دسته و معیار ← ستونی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="category", y="revenue")
```

![دسته و معیار ← ستونی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_category_metric.png)

### دو دسته ← شمارش گروهی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(grouped, x="category", y="year")
```

![دو دسته ← شمارش گروهی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_two_categories.png)

### لیست ویژگی‌های X

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x=["revenue","visits"])
```

![لیست ویژگی‌های X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_list.png)

### تاپل ویژگی‌های X

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x=("revenue","visits"))
```

![تاپل ویژگی‌های X](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_x_tuple.png)

</details>

<details markdown="1">
<summary>y · 5 مثال</summary>


### Y عددی ← هیستوگرام افقی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, y="revenue")
```

![Y عددی ← هیستوگرام افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_numeric.png)

### Y دسته‌ای ← شمارش

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, y="category")
```

![Y دسته‌ای ← شمارش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_category.png)

### دو عدد ← پراکندگی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="visits", y="revenue")
```

![دو عدد ← پراکندگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_numeric_pair.png)

### معیار و دسته ← ستونی افقی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="revenue", y="category")
```

![معیار و دسته ← ستونی افقی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_category_metric.png)

### لیست ویژگی‌های Y

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="category", y=["revenue","visits"])
```

![لیست ویژگی‌های Y](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_y_list.png)

</details>

<details markdown="1">
<summary>hue · 2 مثال</summary>


### خط گروهی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(trend, x="date", y="sales_k", hue="region")
```

![خط گروهی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_hue_category.png)

### بدون hue

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="visits", y="revenue", hue=None)
```

![بدون hue](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_hue_none.png)

</details>

<details markdown="1">
<summary>options · 3 مثال</summary>


### ارسال bins به هیستوگرام

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="revenue", bins=7)
```

![ارسال bins به هیستوگرام](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_bins.png)

### ارسال عنوان Farinam

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.show(df, x="category", y="revenue", title="auto")
```

![ارسال عنوان Farinam](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_title.png)

### ارسال محور مقصد

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fig, ax=plt.subplots()
fl.show(df, x="revenue", ax=ax)
```

![ارسال محور مقصد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_show_options_ax.png)

</details>

<a id="polish"></a>
## `fl.polish`

`polish(ax_or_fig: matplotlib.axes._axes.Axes | matplotlib.figure.Figure, *, kind: str | None = None, **options)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>ax_or_fig · 2 مثال</summary>


### بهبود محور بومی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax)
```

![بهبود محور بومی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ax_or_fig_axis.png)

### بهبود کل شکل

تابع روی تمام محورها اجرا می‌شود؛ برای هندسهٔ مبهم ممکن است تعیین نوع لازم باشد.

```python
fig, axes=plt.subplots(1,2)
sns.barplot(data=df,x='category',y='revenue',errorbar=None,ax=axes[0])
sns.histplot(data=df,x='revenue',ax=axes[1])
fl.polish(fig)
```

![بهبود کل شکل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ax_or_fig_figure.png)

</details>

<details markdown="1">
<summary>kind · 12 مثال</summary>


### نوع صریح: bar

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="bar")
```

![نوع صریح: bar](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_bar.png)

### نوع صریح: count

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.countplot(data=df, x="category")
fl.polish(ax, kind="count")
```

![نوع صریح: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_count.png)

### نوع صریح: hist

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.histplot(data=df, x="revenue", bins=12)
fl.polish(ax, kind="hist")
```

![نوع صریح: hist](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_hist.png)

### نوع صریح: line

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, kind="line")
```

![نوع صریح: line](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_line.png)

### نوع صریح: density

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.kdeplot(data=df, x="revenue")
fl.polish(ax, kind="density")
```

![نوع صریح: density](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_density.png)

### نوع صریح: point

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.pointplot(data=grouped, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind="point")
```

![نوع صریح: point](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_point.png)

### نوع صریح: scatter

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, kind="scatter")
```

![نوع صریح: scatter](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_scatter.png)

### نوع صریح: categorical

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.stripplot(data=ab, x="category", y="revenue", jitter=False)
fl.polish(ax, kind="categorical")
```

![نوع صریح: categorical](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_categorical.png)

### نوع صریح: box

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.boxplot(data=ab, x="category", y="revenue", width=.52)
fl.polish(ax, kind="box")
```

![نوع صریح: box](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_box.png)

### نوع صریح: heatmap

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.heatmap(corr, cmap="vlag", vmin=-1, vmax=1, cbar=False)
fl.polish(ax, kind="heatmap")
```

![نوع صریح: heatmap](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_heatmap.png)

### نوع صریح: ecdf

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.ecdfplot(data=df, x="revenue")
fl.polish(ax, kind="ecdf")
```

![نوع صریح: ecdf](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_ecdf.png)

### تشخیص خودکار نوع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, kind=None)
```

![تشخیص خودکار نوع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_kind_auto.png)

</details>

<details markdown="1">
<summary>unit · 1 مثال</summary>


### نمایش دلار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, unit="$")
```

![نمایش دلار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_unit_currency.png)

</details>

<details markdown="1">
<summary>title · 4 مثال</summary>


### عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title="auto")
```

![عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_auto.png)

### عنوان خودکار True

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title=True)
```

![عنوان خودکار True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_true.png)

### عنوان دلخواه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title="Revenue")
```

![عنوان دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_text.png)

### بدون عنوان خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, title=False)
```

![بدون عنوان خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_title_false.png)

</details>

<details markdown="1">
<summary>subtitle · 1 مثال</summary>


### زیرعنوان

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, subtitle="Mean revenue")
```

![زیرعنوان](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_subtitle_text.png)

</details>

<details markdown="1">
<summary>source · 1 مثال</summary>


### منبع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, source="ERP 2026")
```

![منبع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_source_text.png)

</details>

<details markdown="1">
<summary>ref · 6 مثال</summary>


### مرجع عددی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref=65000)
```

![مرجع عددی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_number.png)

### مرجع میانگین

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref="mean")
```

![مرجع میانگین](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_mean.png)

### مرجع میانه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref="median")
```

![مرجع میانه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_median.png)

### مرجع نام‌دار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, ref={"Target":65000, "Median":"median"})
```

![مرجع نام‌دار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_dict.png)

### مرجع تاریخی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, ref="2026-06-01")
```

![مرجع تاریخی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_date.png)

### بازهٔ تاریخی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, ref={"Promo":("2026-06-01","2026-09-01")})
```

![بازهٔ تاریخی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_ref_span.png)

</details>

<details markdown="1">
<summary>stats · 2 مثال</summary>


### همبستگی پراکندگی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, stats=True)
```

![همبستگی پراکندگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_stats_true.png)

### بدون آمار اضافه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, stats=False)
```

![بدون آمار اضافه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_stats_false.png)

</details>

<details markdown="1">
<summary>pct · 2 مثال</summary>


### سهم از مجموع رسم‌شده

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, pct=True)
```

![سهم از مجموع رسم‌شده](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_true.png)

### بدون سهم اضافه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, pct=False)
```

![بدون سهم اضافه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_false.png)

</details>

<details markdown="1">
<summary>pct_change · 2 مثال</summary>


### تغییر ابتدا تا انتها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, pct_change=True)
```

![تغییر ابتدا تا انتها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_change_true.png)

### بدون درصد تغییر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend[trend.region == "North"], x="date", y="sales_k", errorbar=None)
fl.polish(ax, pct_change=False)
```

![بدون درصد تغییر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_pct_change_false.png)

</details>

<details markdown="1">
<summary>diff · 2 مثال</summary>


### اختلاف گروهی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
fl.polish(ax, diff=True)
```

![اختلاف گروهی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_diff_true.png)

### بدون اختلاف گروهی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=grouped, x="category", y="revenue", hue="year", errorbar=None)
fl.polish(ax, diff=False)
```

![بدون اختلاف گروهی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_diff_false.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 مثال</summary>


### برچسب مستقیم خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels="auto")
```

![برچسب مستقیم خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_auto.png)

### برچسب مستقیم روشن

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels=True)
```

![برچسب مستقیم روشن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_true.png)

### برچسب مستقیم خاموش

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.lineplot(data=trend, x="date", y="sales_k", hue="region", errorbar=None)
fl.polish(ax, direct_labels=False)
```

![برچسب مستقیم خاموش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_direct_labels_false.png)

</details>

<details markdown="1">
<summary>max_labels · 2 مثال</summary>


### محدودکردن مارکرها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, max_labels=3)
```

![محدودکردن مارکرها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_max_labels_limited.png)

### سقف صفر مارکر

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, max_labels=0)
```

![سقف صفر مارکر](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_max_labels_zero.png)

</details>

<details markdown="1">
<summary>highlight_mode · 3 مثال</summary>


### تأکید خودکار

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="auto")
```

![تأکید خودکار](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_auto.png)

### تأکید تمرکزی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="focus")
```

![تأکید تمرکزی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_focus.png)

### تأکید جزئیات

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.scatterplot(data=df, x="visits", y="revenue")
fl.polish(ax, highlight_mode="detail")
```

![تأکید جزئیات](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlight_mode_detail.png)

</details>

<details markdown="1">
<summary>highlights · 2 مثال</summary>


### مارکر خودکار روشن

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, highlights=True)
```

![مارکر خودکار روشن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlights_true.png)

### مارکر خودکار خاموش

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, highlights=False)
```

![مارکر خودکار خاموش](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_highlights_false.png)

</details>

<details markdown="1">
<summary>data · 1 مثال</summary>


### معرفی منبع موجود

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, data=df, kind="bar")
```

![معرفی منبع موجود](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_data_source.png)

</details>

<details markdown="1">
<summary>focus · 7 مثال</summary>


### تمرکز: name

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="Electronics")
```

![تمرکز: name](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_name.png)

### تمرکز: list

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus=["Home","Electronics"])
```

![تمرکز: list](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_list.png)

### تمرکز: tuple

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus=("Home","Electronics"))
```

![تمرکز: tuple](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_tuple.png)

### تمرکز: set

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus={"Home","Electronics"})
```

![تمرکز: set](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_set.png)

### تمرکز: dict

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus={"Electronics":"green","Toys":"red"})
```

![تمرکز: dict](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_dict.png)

### تمرکز: top

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="top")
```

![تمرکز: top](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_top.png)

### تمرکز: bottom

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, focus="bottom")
```

![تمرکز: bottom](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_focus_bottom.png)

</details>

<details markdown="1">
<summary>options · 1 مثال</summary>


### دیکشنری گزینه‌ها

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
fl.polish(ax, **{"title":"Revenue"})
```

![دیکشنری گزینه‌ها](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_polish_options_mapping.png)

</details>

<a id="use"></a>
## `fl.use`

`use(*, theme: Literal['auto', 'light', 'dark'] = 'auto', preset: str = 'clean', title: str | bool | None = None, source: str | None = None, unit: str | None = None, direct_labels: str | bool = 'auto', dpi: float = 120, pandas_options: bool = True, dual_svg: bool = False, font: str | None = None) -> farinam_lab.session.Session`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>theme · 3 مثال</summary>


### تنظیم theme: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(theme="auto")
print(config.theme)
```

![تنظیم theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_auto.png)

### تنظیم theme: "light"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(theme="light")
print(config.theme)
```

![تنظیم theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_light.png)

### تنظیم theme: "dark"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(theme="dark")
print(config.theme)
```

![تنظیم theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_theme_dark.png)

</details>

<details markdown="1">
<summary>preset · 4 مثال</summary>


### تنظیم preset: "clean"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(preset="clean")
print(config.preset)
```

![تنظیم preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_clean.png)

### تنظیم preset: "story"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(preset="story")
print(config.preset)
```

![تنظیم preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_story.png)

### تنظیم preset: "eda"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(preset="eda")
print(config.preset)
```

![تنظیم preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_eda.png)

### تنظیم preset: "paper"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(preset="paper")
print(config.preset)
```

![تنظیم preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_preset_paper.png)

</details>

<details markdown="1">
<summary>title · 5 مثال</summary>


### تنظیم title: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(title="auto")
print(config.title)
```

![تنظیم title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_auto.png)

### تنظیم title: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(title=True)
print(config.title)
```

![تنظیم title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_true.png)

### تنظیم title: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(title=False)
print(config.title)
```

![تنظیم title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_false.png)

### تنظیم title: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(title=None)
print(config.title)
```

![تنظیم title: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_none.png)

### تنظیم title: "Revenue"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(title="Revenue")
print(config.title)
```

![تنظیم title: "Revenue"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_title_text.png)

</details>

<details markdown="1">
<summary>source · 2 مثال</summary>


### تنظیم source: "ERP 2026"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(source="ERP 2026")
print(config.source)
```

![تنظیم source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_source_text.png)

### تنظیم source: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(source=None)
print(config.source)
```

![تنظیم source: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_source_none.png)

</details>

<details markdown="1">
<summary>unit · 2 مثال</summary>


### تنظیم unit: "$"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(unit="$")
print(config.unit)
```

![تنظیم unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_unit_currency.png)

### تنظیم unit: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(unit=None)
print(config.unit)
```

![تنظیم unit: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_unit_none.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 مثال</summary>


### تنظیم direct_labels: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(direct_labels="auto")
print(config.direct_labels)
```

![تنظیم direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_auto.png)

### تنظیم direct_labels: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(direct_labels=True)
print(config.direct_labels)
```

![تنظیم direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_true.png)

### تنظیم direct_labels: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(direct_labels=False)
print(config.direct_labels)
```

![تنظیم direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_direct_labels_false.png)

</details>

<details markdown="1">
<summary>dpi · 1 مثال</summary>


### تنظیم dpi: 180

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(dpi=180)
print(config.dpi)
```

![تنظیم dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 مثال</summary>


### تنظیم pandas_options: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(pandas_options=True)
print(config.pandas_options)
```

![تنظیم pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_pandas_options_true.png)

### تنظیم pandas_options: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(pandas_options=False)
print(config.pandas_options)
```

![تنظیم pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 مثال</summary>


### تنظیم dual_svg: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(dual_svg=True)
print(config.dual_svg)
```

![تنظیم dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dual_svg_true.png)

### تنظیم dual_svg: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(dual_svg=False)
print(config.dual_svg)
```

![تنظیم dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 مثال</summary>


### تنظیم font: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(font=None)
print(config.font)
```

![تنظیم font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_font_auto.png)

### تنظیم font: "DejaVu Sans"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
config=fl.use(font="DejaVu Sans")
print(config.font)
```

![تنظیم font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_use_font_custom.png)

</details>

<a id="style"></a>
## `fl.style`

`style(**changes: Any) -> Iterator[farinam_lab.session.Session]`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>theme · 3 مثال</summary>


### تنظیم theme: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(theme="auto") as config:
    print(config.theme)
```

![تنظیم theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_auto.png)

### تنظیم theme: "light"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(theme="light") as config:
    print(config.theme)
```

![تنظیم theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_light.png)

### تنظیم theme: "dark"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(theme="dark") as config:
    print(config.theme)
```

![تنظیم theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_theme_dark.png)

</details>

<details markdown="1">
<summary>preset · 4 مثال</summary>


### تنظیم preset: "clean"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(preset="clean") as config:
    print(config.preset)
```

![تنظیم preset: "clean"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_clean.png)

### تنظیم preset: "story"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(preset="story") as config:
    print(config.preset)
```

![تنظیم preset: "story"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_story.png)

### تنظیم preset: "eda"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(preset="eda") as config:
    print(config.preset)
```

![تنظیم preset: "eda"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_eda.png)

### تنظیم preset: "paper"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(preset="paper") as config:
    print(config.preset)
```

![تنظیم preset: "paper"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_preset_paper.png)

</details>

<details markdown="1">
<summary>title · 5 مثال</summary>


### تنظیم title: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(title="auto") as config:
    print(config.title)
```

![تنظیم title: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_auto.png)

### تنظیم title: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(title=True) as config:
    print(config.title)
```

![تنظیم title: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_true.png)

### تنظیم title: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(title=False) as config:
    print(config.title)
```

![تنظیم title: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_false.png)

### تنظیم title: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(title=None) as config:
    print(config.title)
```

![تنظیم title: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_none.png)

### تنظیم title: "Revenue"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(title="Revenue") as config:
    print(config.title)
```

![تنظیم title: "Revenue"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_title_text.png)

</details>

<details markdown="1">
<summary>source · 2 مثال</summary>


### تنظیم source: "ERP 2026"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(source="ERP 2026") as config:
    print(config.source)
```

![تنظیم source: "ERP 2026"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_source_text.png)

### تنظیم source: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(source=None) as config:
    print(config.source)
```

![تنظیم source: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_source_none.png)

</details>

<details markdown="1">
<summary>unit · 2 مثال</summary>


### تنظیم unit: "$"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(unit="$") as config:
    print(config.unit)
```

![تنظیم unit: "$"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_unit_currency.png)

### تنظیم unit: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(unit=None) as config:
    print(config.unit)
```

![تنظیم unit: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_unit_none.png)

</details>

<details markdown="1">
<summary>direct_labels · 3 مثال</summary>


### تنظیم direct_labels: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(direct_labels="auto") as config:
    print(config.direct_labels)
```

![تنظیم direct_labels: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_auto.png)

### تنظیم direct_labels: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(direct_labels=True) as config:
    print(config.direct_labels)
```

![تنظیم direct_labels: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_true.png)

### تنظیم direct_labels: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(direct_labels=False) as config:
    print(config.direct_labels)
```

![تنظیم direct_labels: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_direct_labels_false.png)

</details>

<details markdown="1">
<summary>dpi · 1 مثال</summary>


### تنظیم dpi: 180

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(dpi=180) as config:
    print(config.dpi)
```

![تنظیم dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 مثال</summary>


### تنظیم pandas_options: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(pandas_options=True) as config:
    print(config.pandas_options)
```

![تنظیم pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_pandas_options_true.png)

### تنظیم pandas_options: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(pandas_options=False) as config:
    print(config.pandas_options)
```

![تنظیم pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 مثال</summary>


### تنظیم dual_svg: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(dual_svg=True) as config:
    print(config.dual_svg)
```

![تنظیم dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dual_svg_true.png)

### تنظیم dual_svg: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(dual_svg=False) as config:
    print(config.dual_svg)
```

![تنظیم dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 مثال</summary>


### تنظیم font: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(font=None) as config:
    print(config.font)
```

![تنظیم font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_font_auto.png)

### تنظیم font: "DejaVu Sans"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
with fl.style(font="DejaVu Sans") as config:
    print(config.font)
```

![تنظیم font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_font_custom.png)

</details>

<details markdown="1">
<summary>changes · 1 مثال</summary>


### دیکشنری تنظیم موقت

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
with fl.style(**{"theme":"dark"}) as config:
    print(config.theme)
```

![دیکشنری تنظیم موقت](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_style_changes_mapping.png)

</details>

<a id="setup_notebook"></a>
## `fl.setup_notebook`

`setup_notebook(dpi=120, *, pandas_options=True, theme='auto', dual_svg=True, font=None)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>theme · 3 مثال</summary>


### تنظیم theme: "auto"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(theme="auto")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم theme: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_auto.png)

### تنظیم theme: "light"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(theme="light")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم theme: "light"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_light.png)

### تنظیم theme: "dark"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(theme="dark")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم theme: "dark"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_theme_dark.png)

</details>

<details markdown="1">
<summary>dpi · 1 مثال</summary>


### تنظیم dpi: 180

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(dpi=180)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم dpi: 180](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dpi_custom.png)

</details>

<details markdown="1">
<summary>pandas_options · 2 مثال</summary>


### تنظیم pandas_options: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(pandas_options=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم pandas_options: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_pandas_options_true.png)

### تنظیم pandas_options: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(pandas_options=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم pandas_options: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_pandas_options_false.png)

</details>

<details markdown="1">
<summary>dual_svg · 2 مثال</summary>


### تنظیم dual_svg: True

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(dual_svg=True)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم dual_svg: True](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dual_svg_true.png)

### تنظیم dual_svg: False

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(dual_svg=False)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم dual_svg: False](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_dual_svg_false.png)

</details>

<details markdown="1">
<summary>font · 2 مثال</summary>


### تنظیم font: None

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(font=None)
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم font: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_font_auto.png)

### تنظیم font: "DejaVu Sans"

گزینه برای جلسه اعمال می‌شود؛ style پس از خروج تنظیم قبلی را بازمی‌گرداند. بعضی تنظیم‌های نمایش به محیط نوت‌بوک وابسته‌اند.

```python
fl.setup_notebook(font="DejaVu Sans")
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![تنظیم font: "DejaVu Sans"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_setup_notebook_font_custom.png)

</details>

<a id="reset"></a>
## `fl.reset`

`reset() -> None`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>state · 1 مثال</summary>


### بازگردانی تنظیم جلسه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.use(theme="dark")
fl.reset()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
```

![بازگردانی تنظیم جلسه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_state_session.png)

</details>

<a id="reset_notebook"></a>
## `fl.reset_notebook`

`reset_notebook()`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>state · 1 مثال</summary>


### بازگردانی تنظیم قدیمی نوت‌بوک

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
fl.setup_notebook(theme="dark")
fl.reset_notebook()
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
```

![بازگردانی تنظیم قدیمی نوت‌بوک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_reset_notebook_state_theme.png)

</details>

<a id="grid"></a>
## `fl.grid`

`grid(*args, rows=None, cols=None, row=None, col=None, share_x=False, share_y=False, size='auto')`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>args · 3 مثال</summary>


### سه پنل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(3)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![سه پنل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_count.png)

### سطر و ستون

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(2, 2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2, 1))
g.fl.setup()
```

![سطر و ستون](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_pair.png)

### الگوی موزاییک

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid("AB / CC")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g("C"))
g.fl.setup()
```

![الگوی موزاییک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_args_mosaic.png)

</details>

<details markdown="1">
<summary>rows · 1 مثال</summary>


### سطر با نام جمع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(rows=2, cols=1)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2, 1))
g.fl.setup()
```

![سطر با نام جمع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_rows_plural.png)

</details>

<details markdown="1">
<summary>cols · 1 مثال</summary>


### ستون با نام جمع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(rows=1, cols=2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1,2))
g.fl.setup()
```

![ستون با نام جمع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_cols_plural.png)

</details>

<details markdown="1">
<summary>row · 1 مثال</summary>


### سطر با نام مفرد

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(row=2, col=1)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(2,1))
g.fl.setup()
```

![سطر با نام مفرد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_row_singular.png)

</details>

<details markdown="1">
<summary>col · 1 مثال</summary>


### ستون با نام مفرد

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(row=1, col=2)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1,2))
g.fl.setup()
```

![ستون با نام مفرد](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_col_singular.png)

</details>

<details markdown="1">
<summary>share_x · 2 مثال</summary>


### محور X مشترک

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1,2, share_x=True)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![محور X مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_x_true.png)

### محور X مستقل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1,2, share_x=False)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![محور X مستقل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_x_false.png)

</details>

<details markdown="1">
<summary>share_y · 2 مثال</summary>


### محور Y مشترک

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1,2, share_y=True)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![محور Y مشترک](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_y_true.png)

### محور Y مستقل

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1,2, share_y=False)
sns.histplot(data=df,x="revenue",ax=g(1))
sns.histplot(data=ab,x="revenue",ax=g(2))
g.fl.setup()
```

![محور Y مستقل](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_share_y_false.png)

</details>

<details markdown="1">
<summary>size · 9 مثال</summary>


### اندازهٔ گرید: "auto"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="auto")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "auto"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_auto.png)

### اندازهٔ گرید: None

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size=None)
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: None](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_none.png)

### اندازهٔ گرید: "small"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="small")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "small"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_small.png)

### اندازهٔ گرید: "medium"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="medium")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "medium"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_medium.png)

### اندازهٔ گرید: "wide"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="wide")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "wide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_wide.png)

### اندازهٔ گرید: "tall"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="tall")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "tall"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_tall.png)

### اندازهٔ گرید: "square"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="square")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "square"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_square.png)

### اندازهٔ گرید: "slide"

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size="slide")
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: "slide"](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_slide.png)

### اندازهٔ گرید: (9,4)

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
g=fl.grid(1, size=(9,4))
sns.barplot(data=df,x="category",y="revenue",errorbar=None,ax=g(1))
g.fl.setup()
```

![اندازهٔ گرید: (9,4)](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_grid_size_tuple.png)

</details>

<a id="save"></a>
## `fl.save`

`save(fig: matplotlib.figure.Figure, path: str | pathlib._local.Path, *, preset: str | None = None, theme: str = 'current', dpi: float | None = None) -> pathlib._local.Path`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fig · 1 مثال</summary>


### شکل Figure

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png")
```

![شکل Figure](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_fig_figure.png)

</details>

<details markdown="1">
<summary>path · 4 مثال</summary>


### مسیر رشته‌ای

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png")
```

![مسیر رشته‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_string.png)

### شیء Path

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
from pathlib import Path
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, Path("slide.png"))
```

![شیء Path](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_pathlib.png)

### خروجی PDF

این نام و حجم واقعی فایل ذخیره‌شده است؛ تصویر خود سند نیست.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
p=fl.save(ax.figure, "chart.pdf")
print(p.name, p.stat().st_size, "bytes")
```

![خروجی PDF](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_pdf.png)

### خروجی SVG

این نام و حجم واقعی فایل ذخیره‌شده است؛ تصویر خود سند نیست.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
p=fl.save(ax.figure, "chart.svg")
print(p.name, p.stat().st_size, "bytes")
```

![خروجی SVG](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_path_svg.png)

</details>

<details markdown="1">
<summary>preset · 4 مثال</summary>


### ابعاد اصلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset=None)
```

![ابعاد اصلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_none.png)

### پریست اسلاید

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="slide")
```

![پریست اسلاید](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_slide.png)

### پریست کاغذ

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="paper")
```

![پریست کاغذ](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_paper.png)

### پریست شبکهٔ اجتماعی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", preset="social")
```

![پریست شبکهٔ اجتماعی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_preset_social.png)

</details>

<details markdown="1">
<summary>theme · 3 مثال</summary>


### تم فعلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="current")
```

![تم فعلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_current.png)

### خروجی روشن

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="light")
```

![خروجی روشن](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_light.png)

### خروجی تیره

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", theme="dark")
```

![خروجی تیره](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_theme_dark.png)

</details>

<details markdown="1">
<summary>dpi · 2 مثال</summary>


### وضوح پیش‌فرض

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", dpi=None)
```

![وضوح پیش‌فرض](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_dpi_default.png)

### وضوح دلخواه

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
ax = sns.barplot(data=df, x="category", y="revenue", errorbar=None)
ax.fl.setup()
fl.save(ax.figure, "slide.png", dpi=180)
```

![وضوح دلخواه](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_save_dpi_custom.png)

</details>

<a id="mark_plotly"></a>
## `fl.mark_plotly`

`mark_plotly(fig, *, max_labels=12, role=None, ecdfnorm='probability', highlight_mode=None, exclude=())`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fig · 1 مثال</summary>


### مارکر نمودار بومی Plotly

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig)
fig
```

![مارکر نمودار بومی Plotly](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_fig_native.png)

</details>

<details markdown="1">
<summary>max_labels · 3 مثال</summary>


### سقف برچسب کل شکل: 0

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=0)
fig
```

![سقف برچسب کل شکل: 0](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_0.png)

### سقف برچسب کل شکل: 2

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=2)
fig
```

![سقف برچسب کل شکل: 2](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_2.png)

### سقف برچسب کل شکل: 12

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, max_labels=12)
fig
```

![سقف برچسب کل شکل: 12](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_max_labels_12.png)

</details>

<details markdown="1">
<summary>highlight_mode · 4 مثال</summary>


### حالت تأکید: auto

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="auto")
fig
```

![حالت تأکید: auto](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_auto.png)

### حالت تأکید: focus

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="focus")
fig
```

![حالت تأکید: focus](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_focus.png)

### حالت تأکید: detail

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode="detail")
fig
```

![حالت تأکید: detail](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_detail.png)

### حفظ حالت تأکید فعلی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, highlight_mode=None)
fig
```

![حفظ حالت تأکید فعلی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_highlight_mode_none.png)

</details>

<details markdown="1">
<summary>role · 4 مثال</summary>


### تشخیص خودکار نوع

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.line(trend[trend.region=="North"], x="date", y="sales_k")
fl.mark_plotly(fig, role=None)
fig
```

![تشخیص خودکار نوع](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_auto.png)

### نوع صریح پراکندگی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.scatter(df,x="visits",y="revenue")
fl.mark_plotly(fig, role="scatter")
fig
```

![نوع صریح پراکندگی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_scatter.png)

### نمودار ناحیه‌ای

برای نمودار ناحیه‌ای مارکر نقطهٔ ساختگی ایجاد نمی‌شود.

```python
import plotly.express as px
fig=px.area(trend[trend.region=="North"],x="date",y="sales_k")
fl.mark_plotly(fig, role="area")
fig
```

![نمودار ناحیه‌ای](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_area.png)

### نوع صریح ECDF

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue")
fl.mark_plotly(fig, role="ecdf")
fig
```

![نوع صریح ECDF](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_role_ecdf.png)

</details>

<details markdown="1">
<summary>ecdfnorm · 3 مثال</summary>


### نرمال‌سازی ECDF: probability

نرمال‌سازی باید با ECDF رسم‌شده یکسان باشد.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm="probability")
fl.mark_plotly(fig, role="ecdf", ecdfnorm="probability")
fig
```

![نرمال‌سازی ECDF: probability](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_probability.png)

### نرمال‌سازی ECDF: percent

نرمال‌سازی باید با ECDF رسم‌شده یکسان باشد.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm="percent")
fl.mark_plotly(fig, role="ecdf", ecdfnorm="percent")
fig
```

![نرمال‌سازی ECDF: percent](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_percent.png)

### نرمال‌سازی ECDF: count

نرمال‌سازی باید با ECDF رسم‌شده یکسان باشد.

```python
import plotly.express as px
fig=px.ecdf(df,x="revenue",ecdfnorm=None)
fl.mark_plotly(fig, role="ecdf", ecdfnorm="count")
fig
```

![نرمال‌سازی ECDF: count](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_ecdfnorm_count.png)

</details>

<details markdown="1">
<summary>exclude · 2 مثال</summary>


### بدون نقطهٔ مستثنی

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig, exclude=())
fig
```

![بدون نقطهٔ مستثنی](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_exclude_empty.png)

### استثنای یک نقطهٔ دقیق

کلید استثنا (id(trace)، x، y) است؛ عددها به float تبدیل می‌شوند. شناسه فقط در همان شکل معتبر است.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig, exclude={(id(fig.data[0]), "Electronics", float(s.loc["Electronics"]))})
fig
```

![استثنای یک نقطهٔ دقیق](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_mark_plotly_exclude_point.png)

</details>

<a id="get_plotly_report"></a>
## `fl.get_plotly_report`

`get_plotly_report(fig)`

هر گزینه را جدا باز کن و نتیجه را با حالت پایه مقایسه کن.

<details markdown="1">
<summary>fig · 2 مثال</summary>


### خواندن گزارش مارکر Plotly

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.mark_plotly(fig)
fl.get_plotly_report(fig)
```

![خواندن گزارش مارکر Plotly](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_plotly_report_fig_native.png)

### گزارش قبل از مارکرگذاری

این سلول را اجرا کن و خروجی واقعی را ببین.

```python
import plotly.express as px
fig=px.bar(s.reset_index(),x="category",y="revenue")
fl.get_plotly_report(fig)
```

![گزارش قبل از مارکرگذاری](https://raw.githubusercontent.com/farinamfoghi/farinam-lab-docs/main/docs/images/tutorial/variants/h_get_plotly_report_fig_empty.png)

</details>
