# کار عملی با Farinam Lab ۰٫۷٫۰

سه کار روزمرهٔ تحلیل داده: همبستگی، رتبه‌بندی و شناسایی دادهٔ پرت. در هر بخش ابتدا سؤال تحلیل، سپس اجرا و تفسیر خروجی آمده است.

## پیش‌نیاز

در یک محیط سازگار Python 3.10 تا 3.14 نسخهٔ ۰٫۷٫۰ یا جدیدتر را نصب یا به‌روزرسانی کن. در Jupyter پس از نصب کرنل را Restart کن. تمرین‌ها را در کرنل جداگانه و تازه انجام بده تا داده‌های تمرینی وارد رجیستری کار واقعی نشوند.

```bash
python -m pip install -U farinam-lab
```

[نوت‌بوک قابل‌اجرا](https://github.com/farinamfoghi/farinam-lab-docs/blob/main/examples/analysis-workflows.ipynb) · [English](analysis-workflows.md)

## دادهٔ تمرینی؛ یک بار اجرا کن

این داده‌ها کاملاً تمرینی‌اند و همبستگی‌های مثبت، منفی و ضعیف عمداً در آن‌ها ساخته شده‌اند و نتیجهٔ واقعی کسب‌وکار محسوب نمی‌شوند. برای دادهٔ خودت فقط نام ستون‌ها را جایگزین کن. نسخهٔ ۰٫۷٫۰ یا جدیدتر لازم است.

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import farinam_lab as fl

sales = pd.DataFrame([
    (region, channel, month, base + offset + 10 * month)
    for region, base in zip(["North", "South", "East", "West", "Central"], [180, 90, 130, 60, 110])
    for channel, offset in [("Online", 25), ("Store", 0), ("Partner", -15)]
    for month in range(1, 5)
], columns=["Region", "Channel", "Month", "Revenue"])
sales["Cost"] = sales["Revenue"] * 0.65 + sales["Month"] * 3
sales["Units"] = (sales["Revenue"] / 12).round().astype(int)
sales["Returns"] = ((240 - sales["Revenue"]) / 25 + sales["Month"] % 3).round(1)
sales["WaitDays"] = ((sales["Region"].map({"North": 0, "South": 1, "East": 2, "West": 3, "Central": 4}) + sales["Month"]) % 4) + 1

orders = pd.DataFrame({
    "ID": [f"O{i:02d}" for i in range(1, 13)],
    "DeliveryDays": [3, 4, 4, 5, 5, 4, 3, 5, 4, 5, 3, 25],
    "Quantity": [10, 11, 12, 10, 13, 11, 12, 12, 10, 11, 13, 85],
})
sales.head()
```

۵ ردیف اول دادهٔ تمرینی نمایش داده می‌شود.

## ۱. همبستگی با Heatmap معمولی

ماتریس همبستگی متقارن است؛ یک نیمه را نگه دار تا اطلاعات تکراری حذف شود. ابتدا Farinam Lab را import کن. خانه‌ها و عددهای نیمهٔ پنهان حذف می‌شوند و قطر باقی می‌ماند. همبستگی به معنی رابطهٔ علّی نیست.

```python
matrix = sales[["Revenue", "Cost", "Returns", "WaitDays"]].corr(method="spearman")
ax = sns.heatmap(matrix)
ax.fl.setup(mask_upper=True)
plt.show()
```

![۱. همبستگی با Heatmap معمولی (1)](../images/analysis-workflows/correlation-lower-1.png)

## ۲. میان‌بر همبستگی و نیمهٔ دیگر ماتریس

Pearson برای ارتباط خطی، Spearman برای ارتباط یکنواخت بر اساس رتبه، و Kendall برای هم‌خوانی رتبه‌هاست. روش را با سؤال تحلیل انتخاب کن. میان‌بر ستون‌های عددی را انتخاب می‌کند؛ برای حذف شناسه یا سایر ستون‌های نامرتبط، خودت زیرمجموعهٔ ستون‌ها را بده.

```python
ax = fl.corr(sales[["Revenue", "Cost", "Returns", "WaitDays"]],
            method="pearson", triangle="upper", hide_diagonal=True)
plt.show()
```

![۲. میان‌بر همبستگی و نیمهٔ دیگر ماتریس (1)](../images/analysis-workflows/correlation-upper-1.png)

## ۳. رتبه‌بندی؛ قبل و بعد

ابتدا میانگین درآمد هر پنج منطقه را ببین. سپس فقط دو میانگین بیشترین و یک میانگین کمترین را نگه دار. انتخاب بر اساس مقدار رسم‌شده است، نه سفارش‌های خام. تابع تجمیع Seaborn (estimator) تغییر نمی‌کند.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(title="All regions: mean revenue")
plt.show()

ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top=2, bottom=1, title="Two highest and one lowest")
plt.show()
```

![۳. رتبه‌بندی؛ قبل و بعد (1)](../images/analysis-workflows/ranking-before-after-1.png)

![۳. رتبه‌بندی؛ قبل و بعد (2)](../images/analysis-workflows/ranking-before-after-2.png)

## ۴. برچسب‌گذاری بدون حذف ستون‌ها

اگر همهٔ مناطق باید دیده شوند، از top_labels و bottom_labels استفاده کن. همهٔ ستون‌ها باقی می‌مانند و فقط برچسب‌های موردنظر اولویت می‌گیرند. در صورت کمبود فضا ممکن است تعداد برچسب‌ها کمتر باشد.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top_labels=2, bottom_labels=1, highlight=True)
plt.show()
```

![۴. برچسب‌گذاری بدون حذف ستون‌ها (1)](../images/analysis-workflows/ranking-labels-1.png)

## ۵. انتخاب Hue و رتبه‌بندی در گروه

برای انتخاب چند گروه مشخص hue_include و برای رتبه‌بندی گروه‌ها top_hue یا bottom_hue را به کار ببر. اینجا مجموع درآمد هر کانال معیار انتخاب است؛ within_hue سپس دو ستون برتر هر کانال منتخب را نگه می‌دارد. جمع داده‌های اصلی با میانگین ارتفاع ستون‌ها یکی نیست.

```python
ax = sns.barplot(data=sales, x="Region", y="Revenue", hue="Channel", estimator="sum", errorbar=None)
ax.fl.setup(top_hue=2, hue_rank_by="sum", top=2, rank_scope="within_hue")
plt.show()

ax = sns.barplot(data=sales, x="Region", y="Revenue", hue="Channel", estimator="sum", errorbar=None)
ax.fl.setup(hue_include=["Online", "Store"], top_labels=1, rank_scope="within_hue")
plt.show()
```

![۵. انتخاب Hue و رتبه‌بندی در گروه (1)](../images/analysis-workflows/hue-selection-1.png)

![۵. انتخاب Hue و رتبه‌بندی در گروه (2)](../images/analysis-workflows/hue-selection-2.png)

## ۶. فقط نقاط مهم نمودار خطی

کل روند ماهانه را نگه دار؛ فقط مقدار بالاتر را با برچسب برجسته کن. اگر شناسهٔ گروه‌ها و معیار روشن باشد، انتخاب hue نیز روی نمودار خطی کاربرد دارد.

```python
ax = sns.lineplot(data=sales, x="Month", y="Revenue", estimator="mean", errorbar=None)
ax.fl.setup(top_labels=1, highlight=True)
plt.show()
```

![۶. فقط نقاط مهم نمودار خطی (1)](../images/analysis-workflows/line-labels-1.png)

## ۷. ثبت داده‌های پرت با Boxplot

پس از import، Boxplot را از DataFrame دارای نام ستون رسم کن تا گزارش سطرهای واقعی قابل‌تأیید باشد. تعیین شناسهٔ ثابت داده و ستون یکتای ID به اتصال چند تحلیل کمک می‌کند. add بی‌سروصدا ثبت می‌کند و هیچ سطر منبعی را حذف یا تغییر نمی‌دهد. دادهٔ پرت لزوماً خطا نیست.

```python
before = orders.copy(deep=True)
ax = sns.boxplot(data=orders, y="DeliveryDays")
ax.fl.setup(dataset_id="training-orders-v1", id_col="ID", outliers="add")
plt.show()

ax = sns.boxplot(data=orders, y="Quantity")
ax.fl.setup(dataset_id="training-orders-v1", id_col="ID", outliers="add")
plt.show()

registry = fl.outliers(dataset_id="training-orders-v1")
assert orders.equals(before)
assert len(registry) == 1
assert registry["Outlier_Count"].iloc[0] == 2
registry[["ID", "Outlier_Count", "Outlier_Columns", "Review_Status"]]
```

![۷. ثبت داده‌های پرت با Boxplot (1)](../images/analysis-workflows/outlier-register-1.png)

![۷. ثبت داده‌های پرت با Boxplot (2)](../images/analysis-workflows/outlier-register-2.png)

**نتیجهٔ مورد انتظار در این مثال:** شناسهٔ O12 فقط یک بار در رجیستری دیده می‌شود؛ Outlier_Count برابر ۲ و ستون‌های پرت DeliveryDays و Quantity هستند.

## ۸. بررسی، جزئیات و خلاصهٔ رجیستری

یک مشاهده در دو متغیر پرت تشخیص داده شده است. details تشخیص‌های جداگانه را نشان می‌دهد و summary هم تعداد مشاهدات یکتا و هم تعداد متغیرهای پرت را. تصمیم بررسی باید مستند باشد؛ یادداشت این مثال صرفاً تمرینی است.

```python
row = registry.iloc[0]
fl.review_outlier(row.dataset_id, row.row_key, status="Retained", notes="Synthetic practice observation")
details = fl.outliers(dataset_id="training-orders-v1", view="details")
display_columns = ["variable", "value", "direction", "Review_Status"]
print(details[display_columns].to_string(index=False))
fl.outliers(dataset_id="training-orders-v1", summary=True)
```

**خلاصه:** یک مشاهده و دو تشخیص متغیر. وضعیت Retained فقط تصمیم ثبت‌شده است؛ هیچ سطری را تغییر نمی‌دهد.

## انتخاب دستور رتبه‌بندی

| اگر می‌خواهی… | گزینه |
|---|---|
| چند دستهٔ بالاتر یا پایین‌تر در نمودار ستونی دیده شوند | `top=5` یا `bottom=5` |
| فقط عددهای مهم نمایش داده شوند | `top_labels=3, bottom_labels=2` |
| همان عددها برجسته شوند | `top_labels=3, highlight=True` |
| فقط گروه‌های مشخص دیده شوند | `hue_include=["Online", "Store"]` |
| یک گروه از نمایش حذف شود | `hue_exclude=["Partner"]` |
| گروه‌ها بر اساس مجموع / میانگین / میانه / تعداد رتبه‌بندی شوند | `top_hue=2, hue_rank_by="sum"` یا `bottom_hue=1, hue_rank_by="mean"` |
| رتبه‌بندی در هر Hue یا هر x جداگانه باشد | `rank_scope="within_hue"` یا `rank_scope="within_x"` |

برای مقایسهٔ مقدارهای واقعی ستون‌ها، اول estimator را تعیین کن (مثلاً mean یا sum). Farinam Lab تخمین Seaborn را دوباره محاسبه نمی‌کند. برای رسم همهٔ ستون‌ها بدون رتبه‌بندی، `ax.fl.reset()` یا اجرای مجدد `ax.fl.setup()` کافی است. در صورت تساوی رتبه‌ها، ترتیب اصلی نمودار تعیین‌کننده است؛ دسته‌ای دوباره نمایش داده نمی‌شود.

## فرمان‌های سریع

| دستور | نتیجه |
|---|---|
| `ax.fl.setup(outliers="view")` | جدول داده‌های پرت همان نمودار، بدون افزودن به رجیستری |
| `ax.fl.setup(outliers="add")` | ثبت بی‌سروصدا در رجیستری؛ بدون Widget |
| `ax.fl.setup(outliers="registry")` | نمایش رجیستری تجمیعی |
| `ax.fl.setup(outliers="summary")` | نمایش خلاصهٔ رجیستری |
| `ax.fl.outliers()` | DataFrame واقعی موارد پرت نمودار |
| `fl.outliers(min_count=2)` | مشاهدات ثبت‌شده با حداقل دو متغیر پرت |
| `ax.fl.reset()` | بازگردانی ظاهر نمودار؛ رجیستری پاک نمی‌شود |

برای انتخاب بخشی از جدول، `ax.fl.setup(outliers="add", outlier_rows=[0])` سطر اول جدول `ax.fl.outliers()` را ثبت می‌کند. این شماره، اندیس DataFrame اصلی نیست.

### نگهداری و خروجی گرفتن

رجیستری پیش‌فرض در حافظهٔ کرنل است. در صورت نیاز و با یک نام فایل محلی، قبل از تحلیل ذخیره‌سازی JSON را فعال کن. برای ادامهٔ کار پس از Restart همان نام فایل، شناسهٔ داده و ستون ID یکتا را استفاده کن. فایل CSV خروجی گزارش است، نه جایگزین دادهٔ اصلی.

```python
fl.outliers(dataset_id="training-orders-v1", export="outliers.csv")
# Optional local persistence in a fresh session:
fl.configure_outliers("my_registry.json")
```

## محدودیت‌ها و خطاهای رایج

- در نمودار عادی Heatmap از correlation=False استفاده کن؛ correlation=True فقط وقتی داده واقعاً ماتریس همبستگی است. annot=False همچنان محترم است.
- top و bottom برای Barplot و Countplot دسته‌ای هستند. برای Lineplot و Scatterplot از top_labels / bottom_labels استفاده کن.
- در گروه‌بندی global، هر ستون دسته/Hue یک مقدار مستقل است؛ within_hue رتبهٔ داخل Hue و within_x رتبهٔ داخل دسته یا مختصات x است. ابتدا انتخاب Hue، سپس رتبه و بعد برچسب انجام می‌شود.
- برای hue_rank_by از mean، sum، median یا count استفاده کن. داده، ستون‌ها و Hue باید قابل‌تأیید باشند؛ اگر داده تغییر کرده، نمودار را دوباره بساز.
- Plotly، Hue پیوسته، ستون‌های انباشته یا هندسهٔ مبهم از همهٔ کنترل‌های رتبه‌بندی جدید پشتیبانی نمی‌کنند. Boxplot بی‌نام، محور تبدیل‌شده یا منبع نامطمئن ممکن است شناسهٔ سطر نداشته باشد.
- اگر دادهٔ پرت تأیید نشد، data=، x=، y= و در صورت نیاز hue=، whis= را دقیقاً مطابق نمودار بده. در دادهٔ اصلی تغییر خودکار رخ نمی‌دهد.

## تمرین و پاسخ مورد انتظار

1. در نمودار بخش ۳ فقط کمترین منطقه را نمایش بده. پاسخ: bottom=1؛ West.
2. در بخش ۴ فقط بیشترین مقدار را برچسب بزن. پاسخ: top_labels=1؛ همهٔ پنج ستون باقی می‌مانند.
3. در بخش ۷ یکی از Boxplotها را دوباره با add اجرا کن. پاسخ: رجیستری همچنان یک مشاهده و دو متغیر پرت دارد.

[مرجع API](../API.md) · [جزئیات نسخه](../RELEASE_0.7.0.md)
