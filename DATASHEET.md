# Dataset Card

## Dataset summary

The OpenLTM Dynamometer Card Dataset packages the data used in a Timer-XL
pipeline for normal-pattern reconstruction, anomaly detection, fault
classification, ablation studies, and cross-well evaluation.

The repository owner states that they own the released data and have authority
to publish it under CC BY 4.0.

## Motivation

The dataset is released to make the accompanying time-series experiments
reproducible and to support research on:

- dynamometer-card reconstruction;
- anomaly detection from reconstruction error;
- structure-aware adaptive patching;
- oil-well operating-condition classification;
- cross-well generalization.

## Composition

### Stage-I normal data

- 10,500 normal cards.
- 200 points per card.
- Used to train, validate, and test the reconstruction model.
- Fault samples are not used to optimize the Stage-I Timer-XL model.

### Stage-II fixed split

- Five fault classes.
- 700 training cards and 300 test cards per class.
- 3,500 training and 1,500 test cards in total.
- The package name retains `gan_split` to match the experiment artifact name.

### Ablation and threshold data

- 999 normal cards.
- 1,000 cards for each of five fault classes.
- Used for threshold fitting, model-component ablations, masking ablations, and
  method comparisons.

### Cross-well data

| Class | Cards |
|---|---:|
| normal | 1,000 |
| gas influence | 216 |
| pump collision | 84 |
| sand production | 89 |
| supply insufficient | 197 |
| valve leakage | 141 |

## Data format

All model-ready files are CSV files with columns `WY`, `DL`, `GL`, and `ZH`.
Cards are stored consecutively without a separate card identifier. Every block
of 200 rows is one card.

Files do not contain personal names, contact information, precise geographic
coordinates, or direct well identifiers. Class labels describe operating
conditions.

## Processing

The released files are the experiment-ready artifacts used by the associated
pipelines. Processing in the source project includes card formatting, channel
alignment, data splitting, adaptive-patch preparation at load time, and, for the
package labeled `gan_split`, data augmentation used by the Stage-II experiment.

The release preserves the exact experiment inputs rather than attempting to
reconstruct an earlier raw-data hierarchy.

## Recommended splits

Use the provided Stage-II `train/` and `test/` directories as fixed splits.
Do not recombine and randomly resplit them when comparing with the reported
classification results.

For Stage-I reconstruction, the source OpenLTM loader performs an ordered
70%/10%/20% train/validation/test split on the normal CSV.

## Limitations

- Performance on these operating conditions does not establish generalization
  to every pump, field, sensor, or acquisition system.
- The classes and sample counts are not representative of real-world fault
  prevalence.
- Adjacent rows within a card are strongly dependent and must not be treated as
  independent samples.
- A model trained with this dataset requires domain validation before use in an
  operational or safety-critical setting.

## Maintenance

Release assets are immutable for a published version. Corrections or additions
will be published under a new semantic version with updated manifests and
checksums.

## License

Creative Commons Attribution 4.0 International (CC BY 4.0). See `LICENSE`.
