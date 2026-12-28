# Website integration copy

## Farinam Lab

**Keep your familiar Seaborn and Matplotlib workflow. See the important evidence faster.**

Farinam Lab is a local-first Python toolkit for notebook-based data analysis. Draw a chart with the original library, then add a single `.fl.setup()` call to refine its presentation or select verified analytical evidence. Native chart objects and original data remain intact unless the user explicitly edits them.

```bash
python -m pip install -U farinam-lab
```

```python
import farinam_lab as fl
import seaborn as sns
g = sns.barplot(data=df, x="Region", y="Revenue")
g.fl.setup(top=5)
```

### Version 0.7.0

- **Intelligent correlation heatmaps.** Automatically recognize a verified correlation matrix, apply appropriate color limits and labels, or explicitly choose a lower/upper/full matrix with Pearson, Spearman or Kendall.
- **Intelligent ranking.** Select top and bottom rendered categories, or keep every observation and label only important values. Select or rank identifiable categorical hue groups. Preserve original estimators.
- **One-command outlier review.** Register source-verified boxplot outliers using `g.fl.setup(outliers="add")`. The central DataFrame consolidates distinct observations, flagged variables, review statuses and notes. No widget or automatic data cleaning is required.

**Built for:** analysts, students and business intelligence practitioners who use Pandas, Seaborn, Matplotlib and supported Plotly workflows.

**Trust and scope:** no account, API key or automatic data upload is required. Farinam Lab 0.5.0+ is a proprietary free-use binary distribution, including permitted personal, teaching and commercial client work. User-created outputs can be shared. Earlier MIT license rights remain unchanged. See [software license](SOFTWARE-LICENSE.md) for terms. Source implementation is private. Outliers are candidates for review, not evidence of wrongdoing or a command to delete records. Ranking and source IDs depend on verified supported chart geometry.

### Official links

- [PyPI install and version availability](https://pypi.org/project/farinam-lab/)
- [Public documentation and examples](https://github.com/farinamfoghi/farinam-lab-docs)
- [Live documentation](https://farinamfoghi.github.io/farinam-lab-docs/)
- [Hands-on guide (English)](guides/analysis-workflows.md) · [Persian guide](guides/analysis-workflows.fa.md)
- [API reference](API.md), [supported charts and limits](CHART_SUPPORT.md) and [release notes](RELEASE_0.7.0.md)

**Release gate:** do not label 0.7.0 as available on PyPI or the live site until the version and official wheel files are actually verified. A draft or candidate is not a public release.
