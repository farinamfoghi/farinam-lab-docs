# Farinam Lab 0.5.0 — binary free-use edition

- The existing `farinam_lab` import, `.fl` accessor and plotting workflow are retained.
- The implementation is distributed in native binary wheels. No source distribution is offered.
- Use the publicly available wheel matching your supported Python version and platform: check [PyPI distribution files](https://pypi.org/project/farinam-lab/#files). There is no general promise of support for every interpreter, operating system or architecture.
- The [Proprietary Free-Use License](SOFTWARE-LICENSE.md) allows personal, educational and commercial use including analytical services for clients and sharing your own outputs. Earlier MIT copies retain their original rights. Bundled fonts retain OFL-1.1.
- The public documentation and examples remain available without exposing the implementation. Tutorial images predate this packaging change; they were rendered against the version described in each guide.

For new installations or upgrades, use:

```bash
python -m pip install -U "farinam-lab[plotly,stats,rtl]"
```

Restart your notebook kernel to load the new installed package. The public package name remains `farinam-lab`.
