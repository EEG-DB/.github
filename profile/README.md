<div align="center">

# EEGDB

### A Neurophysiological Data Platform for Research and AI

**Store · Organize · Annotate · Query · Analyze · Simulate**

From raw neural signals to reproducible AI-ready datasets.

[Website](https://eegdb.net) · [Quick start](https://github.com/EEG-DB/eeg-db#快速开始) · [Documentation](https://github.com/EEG-DB/.github/blob/main/README.md) · [Benchmarks](https://github.com/EEG-DB/.github/blob/main/benchmarks/README.md) · [Roadmap](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md)

</div>

## From recordings to research datasets

EEGDB helps researchers organize EEG, MEG and other neurophysiological recordings, review annotations and build versioned datasets. Applications can query selected channels and time ranges across recordings without loading every file into memory.

Consider a sleep study with several nights per participant. A research team can keep each participant’s nights in the same data partition, freeze the signals with a specific set of sleep scores, then retrieve the same 30-second windows for successive experiments.

## Platform capabilities

| Research task | How EEGDB supports it |
| --- | --- |
| Store long recordings | Import EDF files or stream samples into compressed, indexed storage. |
| Organize a cohort | [Link recordings to verified subjects](https://github.com/EEG-DB/eeg-db/blob/main/docs/PEOPLE.md) and review possible identity matches. |
| Review incoming data | Inspect [signal quality](https://github.com/EEG-DB/eeg-db/blob/main/docs/QUALITY.md) and [check for duplicate files and waveforms](https://github.com/EEG-DB/eeg-db/blob/main/docs/DUPLICATES.md). |
| Resolve scoring disagreements | Collect [independent annotations](https://github.com/EEG-DB/eeg-db/blob/main/docs/ANNOTATIONS.md), run blinded review and publish consensus labels. |
| Prepare an experiment | [Split by subject and freeze a dataset](https://github.com/EEG-DB/eeg-db/blob/main/docs/DATASETS.md) with optional published label revisions. |
| Retrieve signals | [Batch windows across recordings](https://github.com/EEG-DB/eeg-db/blob/main/docs/windows.md) by sample index or time, with optional physical unit conversion. |

[Follow a study from import to publication →](https://github.com/EEG-DB/.github/blob/main/docs/platform.md)

## AI and machine learning

A training pipeline can select a partition from a frozen dataset and request up to 256 windows per HTTP call, subject to the server’s sample limits. The snapshot ID keeps the input signals stable as the live database changes.

```mermaid
flowchart LR
    A["Reviewed recordings"] --> B["Dataset snapshot"]
    B --> C["Select a subject partition"]
    C --> D["Read signal windows"]
    D --> E["External training or analysis"]
```

For AI assistants, developers can use the [Swagger specification](https://github.com/EEG-DB/eeg-db/blob/main/docs/swagger.json) to build tools around authorized queries. For example, a tool could compute per-channel statistics locally and send the assistant a summary. A dedicated MCP adapter and a PyTorch data loader are [proposed integrations](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md).

[See a two-recording HTTP request and how to handle gaps →](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md)

## System architecture

Use the server for shared research workflows or embed the storage engine directly in a local application.

```mermaid
flowchart TD
    A["Research tools and ML pipelines"] -->|HTTP| B["EEGDB server"]
    C["Desktop and SDK clients"] -->|HTTP or TCP| B
    B --> D["eegdb-storage"]
    E["Local applications"] -->|Embedded API| D
    D --> F["SQLite metadata"]
    D --> G["Indexed EDB segments"]
    D --> H["eegdb-codec"]
```

[Explore storage, query execution and compression →](https://github.com/EEG-DB/.github/blob/main/docs/architecture.md)

## Project ecosystem

| Project | Description |
| --- | --- |
| [**eeg-db**](https://github.com/EEG-DB/eeg-db) | Neurophysiological time-series database server. |
| [**eegdb-storage**](https://github.com/EEG-DB/eegdb-storage) | Embeddable storage engine for compressed neural signal data. |
| [**eegdb-codec**](https://github.com/EEG-DB/eegdb-codec) | Adaptive signal compression and decompression library. |
| [**eegdb_client_py**](https://github.com/EEG-DB/eegdb_client_py) | Python SDK, desktop application, CLI, and notebook integration. |
| [eeg_convert](https://github.com/EEG-DB/eeg_convert) | Neurophysiological data format conversion. |
| [eeg-simulator](https://github.com/EEG-DB/eeg-simulator) | Physiological EEG simulation and visualization. |

## Storage performance

The December 16, 2026 embedded benchmark imported 78 public EDF recordings (1,014.02 MB) and read every channel after reopening the database. Digital samples were verified after timing.

| Compression profile | Import (MB/s) | Full read (MB/s) | EDB size (MB) | Compression ratio |
| --- | ---: | ---: | ---: | ---: |
| Fast | 260.88 | 411.29 | 513.92 | 1.97× |
| Balanced | 75.97 | 202.14 | 349.24 | 2.90× |
| Smallest | 33.99 | 114.20 | 336.88 | 3.01× |

Rates use original file bytes and median times over three runs per file. The OS cache remained enabled. Short-window latency and network performance require separate measurements.

[Download the 78 recordings and reproduce the test](https://github.com/EEG-DB/.github/blob/main/benchmarks/storage.md) · [Compression results](https://github.com/EEG-DB/.github/blob/main/benchmarks/compression.md) · [Server test plan](https://github.com/EEG-DB/.github/blob/main/benchmarks/database.md)

## Getting started

| I want to... | Start here |
| --- | --- |
| Deploy a neural signal database | [EEGDB Server](https://github.com/EEG-DB/eeg-db#快速开始) |
| Embed signal storage | [Storage Engine](https://github.com/EEG-DB/eegdb-storage#快速使用) |
| Compress neural signals | [Compression Library](https://github.com/EEG-DB/eegdb-codec) |
| Import and browse recordings | [Python Client](https://github.com/EEG-DB/eegdb_client_py) |
| Prepare a training dataset | [Research workflow](https://github.com/EEG-DB/.github/blob/main/docs/platform.md) |
| Read a batch of signal windows | [HTTP example](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md) |
| Run performance tests | [Benchmark guide](https://github.com/EEG-DB/.github/blob/main/benchmarks/README.md) |

## EEG simulation

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator) models cortical sources and projects their activity onto scalp electrodes using EEG forward models. Researchers can vary source activity and noise to test signal processing algorithms under controlled conditions.

[Explore the simulation architecture and screenshots →](https://github.com/EEG-DB/.github/blob/main/docs/simulation.md)

## Research and collaboration

We welcome reproducible experiments, performance evaluations and research collaborations in signal storage, compression and simulation. See the [research directions and roadmap](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md) or visit [eegdb.net](https://eegdb.net).

## Intellectual property and licensing

Patent applications have been filed for certain technologies developed within EEGDB. Related research publications and reproducible experimental results are planned.

EEGDB adopts a component-specific licensing approach.

Academic research, education, personal experimentation, and engineering collaboration are encouraged, subject to the applicable license terms.

Separate commercial authorization may be available for product integration, commercial deployment, redistribution, and hosted services where required by the applicable license.

Please refer to the `LICENSE` file in each repository for specific licensing terms. Nothing in this overview modifies rights previously granted under existing licenses.

For research collaboration, intellectual property inquiries, and commercial licensing, please visit our official website.
