# Farinam Lab 0.3.2

This patch supersedes the GitHub-only 0.3.1 release. Its Linux release gate caught a platform-dependent facet tick-label collision with the shared legend, so 0.3.1 was never published to PyPI.

The release retains all [twelve 0.3.1 fixes](RELEASE_0.3.1.md). The shared legend rail now measures each panel's actual rendered outer tick-label/title bounds and reserves enough space dynamically on manually positioned Seaborn grids, including tall rotated category ticks. When necessary, the figure grows just enough to avoid collapsing the data region. Native panel titles and source data are preserved.

![Native facet grid, light](assets/native/adversarial-facet-032-light.png)

![Native facet grid, dark](assets/native/adversarial-facet-032-dark.png)

![Stress test with long rotated tick labels (dark)](assets/native/adversarial-stress-032-dark.png)

[Full audit, light](assets/native/adversarial-032-light.png) · [Full audit, dark](assets/native/adversarial-032-dark.png) · [JointGrid, light](assets/native/adversarial-joint-032-light.png) · [JointGrid, dark](assets/native/adversarial-joint-032-dark.png). Reproduce with `python examples/adversarial_032.py`.

Upgrade with `python -m pip install -U farinam-lab`.
