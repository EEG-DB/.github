![EEGDB — From Neurons to Data.](https://raw.githubusercontent.com/EEG-DB/.github/main/profile/assets/banner.svg)

[简体中文](https://github.com/EEG-DB/.github/blob/main/profile/README.zh-CN.md) · [Get started](https://github.com/EEG-DB/.github/blob/main/docs/en/get-started/README.md) · [Documentation](https://github.com/EEG-DB/.github/blob/main/README.en.md#documentation) · [Architecture](https://github.com/EEG-DB/.github/blob/main/docs/en/architecture/README.md)

# EEGDB

**EEGDB is a database for EEG, MEG and multichannel physiological signals.** It organizes signals, acquisition events and research annotations by recording. You can retrieve waveforms by channel and time range.

Researchers can import and analyze recordings locally or connect to a shared database to review them independently and publish consensus labels. For repeatable analysis and model training, freeze selected signals and label revisions in a dataset snapshot.

## Choose a component

| Component | Use it to | Output |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md) | Import recordings, view waveforms, analyze signals and manage annotations | Studies, labels and exports |
| [EEGDB Server](https://github.com/EEG-DB/eeg-db/blob/main/README.en.md) | Share databases over TCP and manage accounts, grants and audits | Authenticated network access |
| [EEGDB Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/README.en.md) | Open one database in process, store signals and freeze datasets | Database directory and snapshots |
| [EEGDB Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/README.en.md) | Encode samples and events for a custom container and decode ranges | Binary payloads and algorithm IDs |

```mermaid
flowchart TD
  F[EDF / BDF / FIF / BIDS] --> S[Studio]
  S -->|Local binding| L[Storage in Studio]
  S -->|TCP + TLS| B[EEGDB Server]
  H[Other applications] -->|Protobuf over TLS| B
  B --> T[Storage in Server]
  L --> D[Standalone database]
  T --> M[Team databases]
  T --> C[Shared identity Catalog]
  L --> K[Codec]
  T --> K
```

## From recording to experiment

1. **Import a recording.** Store each night as a study. Verify channels, units and time origin and keep acquisition events.
2. **Inspect waveforms.** Align channels with different sampling rates and use coverage spans to distinguish zeros from gaps.
3. **Publish labels.** Two readers submit independently. A reviewer resolves disagreements and publishes a versioned consensus.
4. **Split the cohort.** Keep all nights from each person in one split, check duplicate signals and freeze the selected revisions.
5. **Repeat an experiment.** Read the same windows by snapshot ID and use saved masks and preprocessing settings in an external training pipeline.

[First recording](https://github.com/EEG-DB/.github/blob/main/docs/en/tutorials/first-recording.md) · [Sleep staging](https://github.com/EEG-DB/.github/blob/main/docs/en/tutorials/sleep-staging.md) · [Team review](https://github.com/EEG-DB/.github/blob/main/docs/en/workflows/review.md) · [Training data](https://github.com/EEG-DB/.github/blob/main/docs/en/tutorials/training.md)

## Use EEGDB in a project

- **Acquisition tools** can store blocks with [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/get-started/README.md) or manage recordings with [Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/get-started/README.md).
- **Research teams** can read batches of windows from a shared service using [Go and Python clients](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/clients/README.md).
- **Teaching and testing** can start with [EEG Simulator](https://github.com/EEG-DB/.github/blob/main/docs/en/simulation/README.md). Generate a known signal to check imports and spectra.

## Lossless storage measurements

The [Storage lossless compression study](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/benchmarks/compression-results.md) covers 79 EDF and 4 BDF files. Each setting used the same inputs and a 10-second cap on dynamic windows. The ratio divides original digital sample bytes by total EDB segment bytes.

| Compression setting | EDB size | Compression ratio |
| --- | ---: | ---: |
| Fast | 551.940 MB | 1.928× |
| Balanced | 371.992 MB | 2.861× |
| Smallest | 360.080 MB | 2.956× |

## Collaboration and licensing

Check each component’s license files for terms of use and distribution. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
