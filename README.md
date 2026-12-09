# hic_down

[![Documentation Status](https://readthedocs.org/projects/hic-down/badge/?version=latest)](https://hic-down.readthedocs.io/en/latest/?badge=latest)

Tools for Hi-C downstream analysis: loops, TADs, differential loops/TADs and
compartments — with ready-made tracks for
[CoolBox](https://github.com/GangCaoLab/CoolBox) visualization.

## Features

- **Loop analysis** — chromatin loops per sample (Juicer tools `hiccups`) and
  differential loops between samples (`hiccupsdiff`)
- **TAD analysis** — TADs per sample (HiCExplorer `hicFindTADs`) and
  differential TADs (`hicDifferentialTAD`)
- **Compartment analysis** — A/B compartments per sample (HiCExplorer `hicPCA`)
- **Visualization** — collects every track for
  [CoolBox](https://github.com/GangCaoLab/CoolBox)

## Requirements

Python 3.7 with `configparser`, `numpy`,
[HiCExplorer](https://hicexplorer.readthedocs.io/) and
[cooler](https://github.com/open2c/cooler); Java for Juicer tools (a
`juicer_tools_1.22.01.jar` is bundled). See
[Installation](https://hic-down.readthedocs.io/en/latest/installation.html)
for details.

## Quick Start

```bash
# keep the repository next to your dlohic result directory
git clone https://github.com/ilead-cong/hic_down.git
ls
# hic_down  result

# generate the configuration file in the working directory
python hic_down/run.py --config

# review the parameters
vim config_hic-down.ini

# run an analysis step
python hic_down/run.py --FindTADs
```

Each step reads all samples from the input directory named in the config and
writes its results to `result_down/`. The full walkthrough — input layout,
every option and the complete config reference — is in the
[Quick Start](https://hic-down.readthedocs.io/en/latest/quickstart.html).

## Visualization

`--CoolBox` collects every track under `result_down/06-CoolBox/` and copies
`CoolBox.ipynb` into `result_down/`:

![coolbox visualization](img/coolbox.png)

## Documentation

Full documentation: **<https://hic-down.readthedocs.io/>**

## Help

```bash
python hic_down/run.py -h
```
