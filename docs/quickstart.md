# Quick Start

## 1. Directory layout

hic_down runs from a working directory that holds the repository next to the
output of the upstream dlohic pipeline:

```text
workdir/
├── hic_down/            # this repository
├── result/              # upstream dlohic output
│   ├── 04-valid/        # one *.pairs.gz per sample
│   └── 05-matrix/       # one *.mcool per sample
└── result_down/         # created by hic_down: all analysis results
```

Every path is stored in `config_hic-down.ini` and can be adapted to any
layout — the tree above is simply what the generated defaults expect.

## 2. Generate and edit the configuration

From the working directory (the one that contains `hic_down/`):

```bash
python hic_down/run.py --config
```

This writes `config_hic-down.ini` into the current directory. All keys and
their defaults are documented in [CLI & configuration](cli.md). Sample names
come from the input file names: `result/05-matrix/M5_sample1.mcool` is sample
`M5_sample1`, `result/04-valid/M5_sample1.pairs.gz` likewise.

Before running, review at least the `GLOBAL` section (input locations and the
`reference` genome) and the section of the step you are about to run.

## 3. Run the analyses

Each option runs one step for **all** samples found in the input directory:

```bash
python hic_down/run.py --FindTADs          # TADs with hicFindTADs
python hic_down/run.py --DiffTADs          # differential TADs, all sample pairs
python hic_down/run.py --FindLoops         # loops with Juicer pre + hiccups
python hic_down/run.py --DiffLoops         # differential loops, all sample pairs
python hic_down/run.py --FindCompartment   # compartments with hicPCA
python hic_down/run.py --CoolBox           # collect tracks for visualization
```

The two differential steps compare every unordered pair of samples and write
one output directory per pair, named `A_VS_B`.

## 4. Where results go

Everything is written below `results_dir` (`result_down/` by default):

```text
result_down/
├── 01-FindTADs/
│   ├── <sample>_tad/            # hicFindTADs output per sample
│   └── 00-AllSamples_domains/   # <sample>_domains.bed for all samples
├── 02-DiffTADs/
│   ├── normalize/               # hicNormalize matrices
│   ├── <A>_VS_<B>/              # one directory per sample pair
│   └── 00-rejected/             # *.diff_tad collected from all pairs
├── 03-FindLoops/
│   ├── hicfile/                 # per-sample .hic built from the pairs files
│   ├── <sample>_loops/          # hiccups output per sample
│   └── 00-merged_loops/         # <sample>_merged_loops.bedpe
├── 04-DiffLoops/
│   ├── <A>_VS_<B>/
│   ├── 00-DiffLoopList1/        # differential loops, first sample of the pair
│   └── 00-DiffLoopList2/        # differential loops, second sample of the pair
├── 05-FindCompartment/
│   ├── <sample>_pca/            # hicPCA output (pca1 and pca2)
│   └── 00-pca1/                 # <sample>_pca1.bigwig for all samples
└── 06-CoolBox/
    ├── mcool/                   # input matrices, copied for plotting
    ├── TAD/                     # TAD domains
    ├── Loop/                    # loops as .bedpe
    └── Compartment/             # pca1 tracks
```

## 5. Visualize with CoolBox

`--CoolBox` collects every sample's tracks under `06-CoolBox/` and copies
`CoolBox.ipynb` into `result_down/`. Launch Jupyter from there and adapt the
paths in the notebook, or plot directly with the CoolBox API:

```python
import os
import coolbox
from coolbox.api import *

os.chdir("/path/to/workdir")

with TrackHeight(2):
    frame = Cool("result_down/06-CoolBox/mcool/M5_sample1.mcool", style='window', color_bar='vertical', depth_ratio=0.5, resolution=25000) + Title("mcool") + TrackHeight(5) + \
        TADCoverage("result_down/06-CoolBox/TAD/M5_sample1_domains.bed", border_only=True, alpha=1) + \
        Arcs("result_down/06-CoolBox/Loop/M5_sample1_loops.bedpe", line_width=2) + Inverted() + TrackHeight(2) + \
        InsuScore("result_down/06-CoolBox/mcool/M5_sample1.mcool", window_size=30) + TrackHeight(2) + Title("Insulation score") + \
        ABCompartment("result_down/06-CoolBox/Compartment/M5_sample1_pca1.bigwig", num_bins=5000, color='lightcoral', threshold=0, threshold_color='lightskyblue', orientation='inverted') + Title("compartment")

frame = XAxis() + frame + XAxis()
frame.properties['width'] = 20
frame.plot("chr1:165000000-170000000")
```

![CoolBox visualization](_static/coolbox.png)
