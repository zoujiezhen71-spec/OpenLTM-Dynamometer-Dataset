# Dynamometer-Dataset

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Training and evaluation data used for Timer-XL reconstruction-based anomaly
detection and second-stage dynamometer-card fault diagnosis.

用于 Timer-XL 重构式异常检测及二阶段示功图故障诊断的训练与测试数据。

## Dataset packages

| Repository archive | Experimental role | Composition | Uncompressed size |
|---|---|---:|---:|
| [`data/stage1-normal.zip`](data/stage1-normal.zip) | Stage-I Timer-XL training, validation, and testing | 10,500 normal cards | 132.35 MiB |
| [`data/stage2-gan-split.zip`](data/stage2-gan-split.zip) | Stage-II classifier training and testing | 3,500 train + 1,500 test cards | 37.85 MiB |
| [`data/ablation-sample-all.zip`](data/ablation-sample-all.zip) | Threshold fitting, ablations, and method comparison | 999 normal + 5,000 fault cards | 43.41 MiB |
| [`data/cross-well.zip`](data/cross-well.zip) | Cross-well generalization evaluation | 1,727 cards | 12.23 MiB |

The repository archives contain the exact CSV files used by the corresponding
experimental pipelines. `manifest.csv` records every file's row count, card
count, byte size, and SHA-256 checksum.

## Data organization

After extracting all four archives into the same directory:

```text
dataset/
├── stage1_normal/
│   └── supply_timeseries_normal_expanded_v3.csv
├── stage2_gan_split/
│   ├── train/
│   └── test/
├── ablation_sample_all/
└── cross_well/
```

Stage-II contains five fault classes:

- `gas_influence`
- `pump_collision`
- `sand`
- `supply_insufficient`
- `valve`

## CSV schema

Every model-ready CSV contains four numeric columns in this stored order:

| Column | Meaning |
|---|---|
| `WY` | displacement (位移) |
| `DL` | current (电流) |
| `GL` | power (功率) |
| `ZH` | load (载荷) |

One dynamometer card consists of 200 consecutive rows. The experiment data loader
reorders the channels to `[DL, GL, WY, ZH]`; reconstruction loss is computed on
`WY` and `ZH`, while `DL` and `GL` are covariates.

## Download

Open the [`data/` directory](data/) and select a ZIP archive. On the file page,
use the download button to save it. To download everything, use GitHub's
`Code` > `Download ZIP` option on the repository page.

Use `SHA256SUMS.txt` to verify the archives. After extraction, `manifest.csv`
provides the expected path, size, row count, card count, schema, and SHA-256 hash
for every CSV file.

## Reproducibility mapping

- Stage-I adaptive Timer-XL uses
  `stage1_normal/supply_timeseries_normal_expanded_v3.csv` only.
- Stage-II fixed-split classification uses `stage2_gan_split/train` and
  `stage2_gan_split/test`.
- Component and masking ablations use `ablation_sample_all`.
- External well evaluation uses `cross_well`.

This repository distributes dataset documentation, manifests, checksums, and
data archives only. It does not contain model, training, evaluation, download,
or verification source code.

## Documentation

- [Dataset card](DATASHEET.md)
- [Per-file manifest](manifest.csv)
- [Archive checksums](SHA256SUMS.txt)

## License

The dataset and repository contents are licensed under the
[Creative Commons Attribution 4.0 International License](LICENSE).

When redistributing or building on this dataset, cite this repository and retain
the license notice.
