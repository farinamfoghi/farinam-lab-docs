# Native chart gallery (v0.3.0)

Every image below comes from a native plotting call followed by the accessor. [Legacy full gallery](../gallery/index.md) remains available for functions and upstream signature examples.

Run `examples/native_gallery.py` from the repository to reproduce the synthetic data and every output.

## Bar

```python
chart=sns.barplot(data=df,x="region",y="sales",errorbar=None)
chart.fl.setup()
```

![bar chart](../assets/native/bar.png)

## Count

```python
chart=sns.countplot(data=df,x="region")
chart.fl.setup()
```

![count chart](../assets/native/count.png)

## Line

```python
chart=sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None)
chart.fl.setup(legend="direct",vert_line={"Launch":"2026-04-01","Event":"2026-04-02","Promo":("2026-04-01","2026-05-01")},title="Launch and campaign")
```

![line chart](../assets/native/line.png)

## Line Dark

```python
chart=sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None)
chart.fl.setup(theme="dark",legend="direct",line_color={"Online":"red","Retail":"blue"},pct_change=True,title="Focused growth")
```

![line-dark chart](../assets/native/line-dark.png)

## Scatter

```python
chart=sns.scatterplot(data=df,x="visits",y="sales")
chart.fl.setup()
```

![scatter chart](../assets/native/scatter.png)

## Hist

```python
chart=sns.histplot(data=df,x="price",bins=12)
chart.fl.setup(unit="$",vert_line="median",data=df,title="auto")
```

![hist chart](../assets/native/hist.png)

## Kde

```python
chart=sns.kdeplot(data=df,x="price",fill=True)
chart.fl.setup(unit="$",vert_line="mean",data=df,title="Price density")
```

![kde chart](../assets/native/kde.png)

## Ecdf

```python
chart=sns.ecdfplot(data=df,x="sales")
chart.fl.setup()
```

![ecdf chart](../assets/native/ecdf.png)

## Box

```python
chart=sns.boxplot(data=df,x="region",y="sales")
chart.fl.setup(data=df,id_col="order_id",title="auto",size="wide")
```

![box chart](../assets/native/box.png)

## Box Dark

```python
chart=sns.boxplot(data=df,x="region",y="sales")
chart.fl.setup(data=df,id_col="order_id",theme="dark",title="auto",size="wide")
```

![box-dark chart](../assets/native/box-dark.png)

## Heatmap

```python
chart=sns.heatmap(df[["visits","sales","price"]].corr(),cmap="vlag",center=0)
chart.fl.setup(mask_upper=True)
```

![heatmap chart](../assets/native/heatmap.png)

## Facets

```python
chart=sns.catplot(data=df,x="region",y="sales",col="channel",kind="bar",errorbar=None)
chart.fl.setup(title="auto")
```

![facets chart](../assets/native/facets.png)

## Custom

```python
chart=sns.barplot(data=df,x="region",y="sales",errorbar=None)
chart.fl.setup(color={"West":"red"},sort="desc",unit="$",show_marker={"West":"{value} ({pct})"},horiz_line={"Target":80},title="auto",subtitle="Displayed mean by region",source="Synthetic data")
```

![custom chart](../assets/native/custom.png)

## Matplotlib

```python
fig, chart=plt.subplots()
chart.boxplot([df.loc[df.region==g,"sales"] for g in ["East","West","North"]])
chart.fl.setup(kind="box",title="Native Matplotlib boxplot")
```

![matplotlib chart](../assets/native/matplotlib.png)

## Pandas

```python
chart=df.groupby("region").sales.mean().plot.bar()
chart.fl.setup()
```

![pandas chart](../assets/native/pandas.png)

## Grid

```python
g=fl.grid(2,2)
sns.barplot(data=df,x="region",y="sales",errorbar=None,ax=g(1,1))
g(1,1).fl.setup(title="Sales by region",color={"West":"red"})
sns.histplot(data=df,x="price",ax=g(1,2))
g(1,2).fl.setup(title="Price distribution",unit="$",vert_line="median",data=df)
sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None,ax=g(2,1))
g(2,1).fl.setup(title="Sales trend",legend="direct")
sns.scatterplot(data=df,x="visits",y="sales",ax=g(2,2))
g(2,2).fl.setup(title="Visits vs sales")
chart=g.fl.setup(title="Sales overview",subtitle="Four complementary views",source="Synthetic data")
```

![grid chart](../assets/native/grid.png)

## Mosaic

```python
g=fl.grid("AB / CC")
sns.barplot(data=df,x="region",y="sales",errorbar=None,ax=g("A"))
sns.histplot(data=df,x="sales",ax=g("B"))
sns.lineplot(data=monthly,x="date",y="sales",hue="channel",errorbar=None,ax=g("C"))
chart=g.fl.setup(title="Sales performance",source="Synthetic data",theme="dark")
```

![mosaic chart](../assets/native/mosaic.png)

## Plotly Stats

```python
import plotly.express as px
chart=px.scatter(df,x="visits",y="sales")
chart.fl.setup(stats=True,x_marker="max",title="Visits and sales")
```

[Open the real interactive chart](../assets/native/plotly-stats.html)

## Plotly Diff

```python
import plotly.graph_objects as go
chart=go.Figure([go.Bar(x=["East","West"],y=[10,20],name="Before"),
                 go.Bar(x=["East","West"],y=[12,15],name="After")])
chart.update_layout(barmode="group")
chart.fl.setup(diff=True,show_marker=False)
```

[Open the real interactive chart](../assets/native/plotly-diff.html)

## Plotly

```python
import plotly.express as px
chart=px.line(monthly,x="date",y="sales",color="channel",markers=True)
chart.fl.setup()
```

[Open the real interactive chart](../assets/native/plotly.html)
