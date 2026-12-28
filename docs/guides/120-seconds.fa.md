# Farinam Lab در ۱۲۰ ثانیه

> **نسخهٔ ۰٫۷٫۰:** [آموزش عملی نسخهٔ ۰٫۷٫۰](../guides/analysis-workflows.fa.md)؛ همبستگی، Top/Bottom، انتخاب Hue و رجیستری داده‌های پرت بدون Widget.


## روش جدید در نسخهٔ ۰٫۳

با دستور معمول سیبرن رسم کن و فقط accessor را اجرا کن. [گالری جدید](native-gallery.md) مثال‌های واقعی را نشان می‌دهد.

```python
import seaborn as sns
import farinam_lab as fl
nemodar = sns.barplot(data=df, x="region", y="sales")
nemodar.fl.setup()
g = fl.grid(1,2)
sns.barplot(data=df,x="region",y="sales",ax=g(1,1))
sns.histplot(data=df,x="sales",ax=g(1,2))
g.fl.setup(title="Overview")
```

![Native grid](../assets/native/grid.png)

[Native accessor reference](../reference/native-accessor.md)

--- 


برای شروع لازم نیست API تازه‌ای برای رسم یاد بگیری. شکل معمول سیبرن، مت‌پلات‌لیب و پلاتلی را حفظ کن و فقط کنترل‌های موردنیازت را اضافه کن.

## ۱. نصب و راه‌اندازی

```python
%pip install -U "farinam-lab[plotly,stats]"
```

```python
from farinam_lab.notebook import *
use(theme="auto", preset="clean")
```

اگر نسخه قبلی قبلاً import شده، کرنل را ری‌استارت کن. برای اجرای دقیق مثال‌های زیر، [سلول داده تمرینی](data.md) را اجرا کن. در پروژه خودت فقط نام دیتافریم و ستون‌ها را جایگزین کن.

## ۲. مقایسه، رتبه‌بندی و برجسته‌کردن

```python
sns.barplot(data=df, x="region", y="sales", estimator="sum",
    top=2, focus={"West":"red"}, sort=True, unit="$",
    errorbar=None, title="auto")
```

![دو دسته برتر و دسته تأکیدی](../assets/charts/control-top-focus.png)

`top` رتبه‌ها را انتخاب می‌کند؛ `focus` حتی دسته‌ای خارج از رتبه‌ها را نگه می‌دارد. `unit` واحد نمایش است، نه تبدیل داده‌ها.

## ۳. روند و اتفاق‌های زمانی

```python
sns.lineplot(data=monthly,x="date",y="sales",hue="channel",
    ref={"Launch":"2026-04-01","Event":"2026-04-02",
         "Campaign":("2026-04-01","2026-05-01")},
    direct_labels=True,errorbar=None,title="Launch and campaign")
```

![روند و برچسب مستقیم](../assets/charts/control-date-events.png)

برای تغییر درصدی سری‌های مشخص، `focus=["Online","Retail"], pct_change=True` را اضافه کن.

## ۴. توزیع و داده پرت

```python
sns.histplot(data=df,x="price",bins=12,unit="$",ref="median",title="auto")
```

![توزیع قیمت](../assets/charts/control-density.png)

```python
ax = sns.boxplot(data=df[df.region.isin(["East","West"])],
    x="region",y="sales",id_col="order_id",show_n=True,title="auto")
```

![چارک‌ها و شناسه داده پرت](../assets/charts/sns-boxplot.png)

اگر جزئیات بیشتری خواستی، `insights(ax).to_markdown()` یا `get_boxplot_report(ax).outliers` را صدا بزن. داده پرت الزاماً خطا نیست.

## ۵. چند نمودار هم‌زمان

```python
sns.barplot(data=df,x=["region","channel","segment"],y="sales",title="auto",errorbar=None)
```

![چند پنل](../assets/charts/control-panels.png)

با `show(df)` نیز می‌توانی یک نمای اولیه از داده‌ها بگیری.

## ۶. انتخاب سبک و خروجی گرفتن

```python
use(preset="story", theme="auto")
ax = sns.barplot(data=df,x="region",y="sales",errorbar=None,max_labels=4)
save(ax.figure, "chart.png", preset="paper", theme="light")
```

| نیاز | دستور |
|---|---|
| سبک ساده / داستان / EDA / مقاله | `use(preset="clean")` / story / eda / paper |
| تعداد | `sns.countplot` |
| روند | `sns.lineplot` |
| رابطه | `sns.scatterplot` / `sns.regplot` |
| توزیع | `sns.histplot` / `sns.kdeplot` / `sns.ecdfplot` |
| پراکندگی گروهی | `sns.boxplot` / `sns.violinplot` |
| همبستگی | `sns.heatmap` |
| قبل و بعد | `dumbbell` |
| سهم تجمعی | `pareto` |
| داده تعاملی | `px.bar` / `px.line` |
| اصلاح نمودار موجود | `polish(ax)` |
| کیفیت داده | `profile_data(df)` / `flag_outliers(df,...)` |
| جدول | `style_table(df)` |
| توضیحات قابل‌استخراج | `insights(ax)` |
| حذف برچسب خودکار | `highlights=False` |
| تنظیم موقت / بازگردانی | `style(...)` / `reset()` |

[گالری همه نمودارها و خروجی‌ها](../gallery/index.md) · [مرجع تمام کنترل‌های Farinam](../reference/controls.md) · [تمام توابع](../reference/functions.md)
