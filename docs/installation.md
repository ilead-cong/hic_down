# Installation

hic_down runs on Python 3.7 and drives three external toolkits:
[HiCExplorer](https://hicexplorer.readthedocs.io/),
[Juicer tools](https://github.com/aidenlab/juicer/wiki/Download) and — for
visualization only — [CoolBox](https://github.com/GangCaoLab/CoolBox).

## Python environment

Create a conda environment and install the dependencies:

```bash
conda create -n hic_down python=3.7
conda activate hic_down
conda install -c anaconda configparser
conda install -c anaconda numpy
conda install -c bioconda -c conda-forge hicexplorer
conda install -c bioconda cooler
```

## Juicer tools (needed for loop analysis)

`--FindLoops` and `--DiffLoops` run Juicer tools through Java. A copy of
`juicer_tools_1.22.01.jar` is bundled with this repository, so all you need
is a working Java runtime:

```bash
java -version
```

If you prefer your own build, download it from the
[Juicer tools wiki](https://github.com/aidenlab/juicer/wiki/Download) and set
`juicertools_dir` in `config_hic-down.ini` to the absolute path of your jar.

## CoolBox (optional, for visualization)

To reproduce the plots shown in the [Quick Start](quickstart.md), install
[CoolBox](https://github.com/GangCaoLab/CoolBox):

```bash
pip install coolbox
```

## Get hic_down

```bash
git clone https://github.com/ilead-cong/hic_down.git
```
