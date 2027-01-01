# شروع سریع Farinam Lab

## نسخهٔ ۰٫۸٫۳

برای انتخاب پنج کشور با بیشترین مقدار در هر سال، بعد از رسم نمودار گروهی در همان سلول بنویسید `fl.setup(top=5, sort="asc")`. کتابخانه ابتدا پنج مقدار بزرگ‌تر را انتخاب می‌کند و سپس آن‌ها را از کوچک به بزرگ می‌چیند. اگر سالی فقط سه کشور داشته باشد، هر سه نمایش داده می‌شوند. همین دستور برای هر دو جهت نمودار کار می‌کند.

[نمونهٔ قابل اجرا](downloads/v083.ipynb) · [تغییرات نسخه](RELEASE_0.8.3.md)

برای دیدن راهنمای فارسی چیدمان نمودارها، `fl.hint("grid", lang="fa")` را اجرا کنید.

## تنظیم یک نمودار از چند نمودار

برای تغییر فقط یک پنل، خروجی همان نمودار را در متغیری مثل `ax` بگیرید و روی آن `ax.fl.setup(bottom=10, sort="asc", interactive=False)` را اجرا کنید. در پایان سلول با `fl.setup(interactive=True)` هر دو پنل را یک‌جا به Plotly تبدیل کنید. [نمونهٔ کامل](RELEASE_0.8.3.md#apply-ranking-to-just-one-panel)

## چیدمان چند نمودار

[نوت‌بوک نمونه](downloads/v082.ipynb) و [راهنمای نمودارهای کنار هم](RELEASE_0.8.2.md) را با یک کرنل تازه اجرا کنید.

برای هر نمودار جای آن را با `ax=fl.at(row, column)` مشخص کنید. شمارهٔ سطر و ستون از ۱ شروع می‌شود. عنوان همان نمودار را با `ax.set(title=...)` بنویسید. برای یکسان کردن بازهٔ محور عمودی، در پایان همان سلول `fl.setup(y_lim=(0, 130))` را اجرا کنید. عدد ۱۳۰ در این مثال متناسب با دادهٔ نمونه است. برای نمودار افقی از `x_lim` استفاده کنید.

اگر سال روی محور افقی است و هر رنگ یک محصول را نشان می‌دهد، برای انتخاب پنج محصول برتر هر سال این خط را بعد از نمودار در همان سلول بگذارید.

```python
fl.setup(top=5, sort="desc")
```

ستون‌های هر سال از بیشترین به کمترین مرتب می‌شوند. برای حفظ ترتیب رنگ‌ها `sort` را حذف کنید. اگر هر سال را در یک پنل جدا رسم کرده‌اید، در پایان سلول `fl.setup(top=5, sort="desc")` کافی است.


> **نسخهٔ ۰٫۷٫۰:** [آموزش عملی نسخهٔ ۰٫۷٫۰](guides/analysis-workflows.fa.md)؛ همبستگی، Top/Bottom، انتخاب Hue و رجیستری داده‌های پرت بدون Widget.


در ترمینال یا نوت‌بوک، آخرین نسخهٔ پایدار را نصب کنید.

```bash
python -m pip install -U "farinam-lab[plotly,stats,rtl]"
```

## 1. نصب و رسم نمودار

یک‌بار فایل نصب را در محیط فعال اجرا کنید. وارد کردن کتابخانه ظاهر جهانی را به‌تنهایی تغییر نمی‌دهد. دادهٔ نمونه را در فصل اول اجرا کنید؛ فصل‌های بعد از همان داده استفاده می‌کنند.

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import farinam_lab as fl

rng = np.random.default_rng(42)
df = pd.DataFrame({
    "region": np.repeat(["North", "South", "East", "West"], 30),
    "channel": np.tile(np.repeat(["Online", "Retail"], 15), 4),
    "revenue": np.round(rng.normal(np.repeat([62000, 43000, 55000, 72000], 30), 6500)),
})
df["id"] = [f"O-{i:03d}" for i in range(len(df))]
df.loc[0, "revenue"] = 110000

ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup()
plt.show()
```

## 2. انتخاب رنگ، مقدار و خط مرجع

رنگ را به‌صورت رشته، فهرست یا دیکشنری تنظیم کنید. در دیکشنری نام واقعی گروه را مشخص کنید. برای هدف و محدوده، خط مرجع اضافه کنید.

```python
ax = sns.barplot(data=df, x="region", y="revenue", errorbar=None)
ax.fl.setup(color={"West": "seagreen"}, show_marker=["max", "min"],
            y_marker={"max": "green"}, horiz_line={"Target": 60000},
            unit="$", y_lim="zero")
plt.show()
```

## 3. واحد، مقیاس، قلم و تم

واحد به محور مقدار تعلق دارد، نه تعداد فراوانی. تنظیمات موقت با خروج از بلوک به حالت قبل برمی‌گردد.

```python
with fl.style(theme="dark", preset="story"):
    ax = sns.histplot(data=df, x="revenue", bins=12)
    ax.fl.setup(data=df, unit="$", vert_line="median", title="auto",
                decimals=1, theme="dark")
    plt.show()
```

## 4. چند نمودار و خروجی

شماره‌گذاری پنل‌ها از یک شروع می‌شود. در موزاییک نام‌دار با نام پنل به آن دسترسی دارید. عنوان و منبع کل صفحه یک‌بار ثبت می‌شود.

```python
months = pd.date_range("2026-01-01", periods=10, freq="MS")
trend = pd.DataFrame({
    "month": np.tile(months, 2),
    "channel": np.repeat(["Online", "Retail"], len(months)),
    "revenue": np.r_[np.linspace(48000, 79000, 10), np.linspace(39000, 55000, 10)] + rng.normal(0, 1800, 20),
})
g = fl.grid(1, 2, size=(12, 4))
sns.barplot(data=df, x="region", y="revenue", errorbar=None, ax=g(1, 1))
sns.lineplot(data=trend, x="month", y="revenue", hue="channel", ax=g(1, 2))
g(1, 2).fl.setup(legend="direct", unit="$", size=None)
g.fl.setup(title="Revenue dashboard", subtitle="Synthetic orders and trend",
           source="Illustrative data", legend="shared")
g.fl.save("dashboard.png", theme="light")
plt.show()
```

## 5. نمودار تعاملی

ابتدا افزونهٔ Plotly را نصب کنید. با interactive=True یک Figure از Plotly برمی‌گردد. با to_plotly() می‌توانید نمودار اصلی را هم نگه دارید.

```python
ax = sns.lineplot(data=df, x="region", y="revenue")
ax.fl.setup(unit="$", title="auto")
fig = ax.fl.to_plotly()
fig
```

## 6. گزارش و ابزارهای تحلیل

برای شناسایی دقیق داده‌های پرت باید دادهٔ اصلی و ستون شناسهٔ صحیح را معرفی کنید. گزارش، پروفایل داده، پارتو و نمودار مقایسه را جداگانه بررسی کنید.

```python
ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(data=df, id_col="id", unit="$")
print(ax.fl.insights().to_markdown())
outliers = fl.flag_outliers(df, "revenue", group_col="region", id_col="id")
profile = fl.profile_data(df)
table = fl.style_table(profile, caption="Column audit")
plt.close("all")
pair = pd.DataFrame({"region": ["North", "South"], "before": [10, 20], "after": [14, 23]})
fl.dumbbell(pair, y="region", left="before", right="after")
plt.close("all")
fl.pareto(df, x="region", y="revenue", unit="$")
plt.close("all")
fl.show(df, x="revenue")
plt.show()
```

[API](API.md) · [Cookbook](COOKBOOK.md) · [Interactive guide](interactive-bridge.md)

## 7. امکانات جدید نسخهٔ ۰٫۷٫۰

برای کار با دادهٔ خودت، متغیر نمودار را از Seaborn بگیر و یکی از دستورهای زیر را متناسب با نوع نمودار اجرا کن.

```python
ax = sns.barplot(data=df, x="region", y="revenue")
ax.fl.setup(top=2)

ax = sns.boxplot(data=df, x="region", y="revenue")
ax.fl.setup(outliers="add", id_col="id")
fl.outliers()
```

[آموزش عملی نسخهٔ ۰٫۷٫۰](guides/analysis-workflows.fa.md)
