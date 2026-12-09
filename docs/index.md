# hic_down

**hic_down** is a toolkit for Hi-C downstream analysis: it finds and compares
loops, TADs and compartments across samples and prepares the results for
visualization with [CoolBox](https://github.com/GangCaoLab/CoolBox).

hic_down wraps [HiCExplorer](https://hicexplorer.readthedocs.io/) and
[Juicer tools](https://github.com/aidenlab/juicer) behind a single
configuration file, so each analysis step is one command.

## Features

- **FindTADs** — TADs for every sample (HiCExplorer `hicFindTADs`)
- **DiffTADs** — differentially enriched TADs between every pair of samples
  (`hicNormalize` + `hicDifferentialTAD`)
- **FindLoops** — chromatin loops for every sample (Juicer tools `pre` +
  `hiccups`)
- **DiffLoops** — differential loops between every pair of samples
  (Juicer tools `hiccupsdiff`)
- **FindCompartment** — A/B compartments for every sample (HiCExplorer
  `hicPCA`)
- **CoolBox** — collect all tracks and visualize the results

Development happens on [GitHub](https://github.com/ilead-cong/hic_down).

```{toctree}
:maxdepth: 2

installation
quickstart
cli
```
