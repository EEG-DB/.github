<div align="center">

# EEGDB

### Data Infrastructure for Neurophysiology

**Simulate · Store · Compress · Query · Explore**

Building efficient and reliable infrastructure for neural signal data.

[Official Website](https://eegdb.net) · [Quick Start](https://github.com/EEG-DB/eeg-db#快速开始) · [Documentation](https://github.com/EEG-DB/eeg-db/tree/main/docs)

</div>

---

## About EEGDB

EEGDB is a research-driven data infrastructure project focused on electroencephalography (EEG), magnetoencephalography (MEG), and other neurophysiological signals.

Neurophysiological recordings present unique challenges in data storage and management, including high sampling rates, multiple channels, long recording durations, complex metadata, and event-oriented analysis.

EEGDB develops specialized databases, storage engines, compression algorithms, simulation software, and engineering tools to address these challenges.

Our goal is to bridge neuroscience research and software engineering by building efficient, reliable, and reusable infrastructure for neurophysiological data.

## EEGDB Ecosystem

| Project | Description |
| --- | --- |
| [**eeg-db**](https://github.com/EEG-DB/eeg-db) | Neurophysiological time-series database server. |
| [**eegdb-storage**](https://github.com/EEG-DB/eegdb-storage) | Embeddable storage engine for neural signals. |
| [**eegdb-codec**](https://github.com/EEG-DB/eegdb-codec) | Adaptive signal compression and decompression library. |
| [**eegdb_client_py**](https://github.com/EEG-DB/eegdb_client_py) | Python SDK, desktop application, CLI, and notebook integration. |
| [**eeg-simulator**](https://github.com/EEG-DB/eeg-simulator) | Physiology-based EEG simulation and visualization software. |
| [**eeg_convert**](https://github.com/EEG-DB/eeg_convert) | Neurophysiological data format conversion tools. |

## EEGDB Database

EEGDB is a specialized time-series database designed for multi-channel neurophysiological recordings.

Unlike general-purpose time-series databases, EEGDB is designed around the characteristics of neural signals, including continuous sampling, channel-specific sampling rates, signal fidelity, and experimental events.

### Key Features

- **Signal-oriented storage:** Designed for high-sampling-rate, multi-channel, and long-duration recordings.
- **Adaptive compression:** Signal-aware compression with support for lossless preservation of digital samples.
- **Channel-level random access:** Retrieve selected channels and time intervals without loading entire recordings.
- **Event-driven retrieval:** Query experimental events and extract corresponding signal epochs.
- **Streaming ingestion:** Support continuous sample ingestion and offline recording imports.
- **Data quality management:** Signal quality inspection, annotations, and integrity verification.
- **Flexible deployment:** Standalone database server and embeddable storage engine.
- **Cross-language integration:** Go, Python, C, and .NET interfaces.

### Architecture

```mermaid
flowchart TD
    A["Research Applications / BCI Systems"]
    B["Python SDK / Desktop / CLI"]
    C["EEGDB Server"]
    D["EEGDB Storage Engine"]
    E["EEGDB Codec"]
    F[("SQLite Metadata")]
    G[("Compressed EDB Segments")]

    A --> B
    A -.->|Embedded API| D
    B -->|HTTP / TCP| C
    B -.->|Local Access| D
    C --> D
    D --> E
    D --> F
    D --> G
```

The modular architecture separates database services, signal persistence, and compression, allowing each core component to be integrated independently.

### Supported Data Formats

| Format | Description |
| --- | --- |
| EDF / EDF+ | European Data Format |
| BDF / BDF+ | BioSemi Data Format |
| FIF | Functional neuroimaging data format |
| BrainVision | BrainVision EEG recording format |
| EEGLAB | EEGLAB dataset format |
| Curry | Curry neurophysiological recording format |
| XDF | Extensible Data Format |
| BIDS | Dataset discovery and metadata integration |
| LSL | Live signal acquisition |

Format support varies by component and import or export implementation.

## EEGDB Codec

[eegdb-codec](https://github.com/EEG-DB/eegdb-codec) is a specialized compression library designed for neural signals and experimental events.

Neural signals contain temporal correlations, varying statistical characteristics, and potential dependencies between channels. EEGDB Codec explores these properties to improve compression efficiency while balancing computational cost and random-access performance.

### Compression Capabilities

- Adaptive encoding strategy selection
- Differential and predictive encoding
- Rice and bit-packing compression
- FLAC and WavPack integration
- Multi-channel compression
- Shared entropy models
- Block-based and segmented encoding
- Range-based decoding
- Lossless integer sample compression

The codec can be used independently of the EEGDB database.

## EEG Simulator

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator) is a physiology-based EEG simulation and visualization application built with MNE-Python and PyQt6.

Rather than simply generating synthetic waveforms at the electrode level, EEG Simulator supports the definition of cortical signal sources and their projection onto scalp electrodes through forward models.

It is designed for neuroscience research, algorithm development, brain-computer interface experiments, education, and neural engineering system validation.

### Simulation Architecture

```mermaid
flowchart TD
    A["Anatomical Model"]
    B["Cortical Signal Sources"]
    C["Source Coupling"]
    D["Forward Model"]
    E["Electrode Montage"]
    F["Noise and Artifacts"]
    G["Simulated EEG"]
    H["Real-time Visualization"]
    I["EDF / FIF / LSL"]

    A --> D
    B --> C
    C --> D
    E --> D
    D --> G
    F --> G
    G --> H
    G --> I
```

### Key Features

| Feature | Description |
| --- | --- |
| **Anatomical Modeling** | Source spaces, cortical surfaces, BEM models, and EEG forward solutions. |
| **Cortical Signal Sources** | Define neural sources using dipoles, cortical patches, and anatomical regions. |
| **Signal Generation** | Oscillations, ERP, sine waves, Gaussian waveforms, transient signals, and custom waveforms. |
| **Source Coupling** | Linear, nonlinear, delayed, and geometry-weighted interactions between sources. |
| **Electrode Configuration** | Configurable electrode montages and output channels. |
| **Noise Simulation** | White, pink, brown, 1/f, power-line, EOG, EMG, and ECG noise. |
| **Real-time Visualization** | Multi-channel waveforms, FFT spectrum, and scalp topographic maps. |
| **Data Output** | EDF and FIF file export, as well as real-time LSL streaming. |
| **Project Management** | Save and reuse simulation configurations. |

### Model Preparation

![EEG Simulator Model Preparation](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/model.png)

### Cortical Signal Sources

![EEG Simulator Signal Sources](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/source.png)

### Real-time Visualization

![EEG Simulator Real-time Visualization](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/realtime.png)

### Applications

- EEG signal processing algorithm validation
- Brain-computer interface experiments
- EEG source localization research
- Functional connectivity experiments
- ERP and oscillatory activity simulation
- Noise and artifact removal algorithm evaluation
- Synthetic EEG dataset generation
- Neuroscience education

[Explore EEG Simulator →](https://github.com/EEG-DB/eeg-simulator)

## Compression & Performance

Efficient neural signal storage is a primary research objective of EEGDB.

### Clinical Sleep Recording

Lossless storage benchmark using a clinical polysomnography recording from the PhysioNet CAP Sleep Database.

| Metric | Result |
| --- | ---: |
| Recording duration | 9 hours 4 minutes |
| Total channels | 22 |
| EEG channels | 13 |
| Original sample size | 534.97 MB |
| Compressed EDB size | 160.86 MB |
| Compressed size | **30.07%** |
| Storage reduction | **69.93%** |
| Compression ratio | **3.33×** |
| Digital sample verification | Exact |

```text
Original Samples  ████████████████████  100.00%
EEGDB             ██████                 30.07%
```

The benchmark uses `nfle1.edf`, a fixed 120-second window, the `smallest` encoding mode, and disabled shared Huffman coding.

### Public EEG Dataset Benchmarks

Historical benchmarks across 75 complete EEG recordings.

| Dataset | Recordings | Fast | Balanced | Smallest |
| --- | ---: | ---: | ---: | ---: |
| EEG Motor Movement/Imagery | 70 | 49.82% | 42.65% | 40.07% |
| CHB-MIT Scalp EEG | 5 | 48.73% | 41.55% | 40.63% |
| **Overall** | **75** | **49.21%** | **42.03%** | **40.39%** |

### Import Performance

| Mode | Compressed EDB | Complete Database | Import Throughput |
| --- | ---: | ---: | ---: |
| Fast | 185.30 MB | 197.24 MB | 93.2 MB/s |
| Balanced | 158.28 MB | 170.22 MB | 13.0 MB/s |
| Smallest | 152.09 MB | 164.03 MB | 12.4 MB/s |

All benchmark recordings were verified through sample-by-sample readback.

Compressed sizes are measured relative to original digital sample bytes. EDB sizes include compressed samples, block headers, and indexes.

Results depend on signal characteristics, software versions, encoding configurations, and test environments.

### Benchmark Resources

- [CAP Sleep Database](https://physionet.org/content/capslpdb/1.0.0/)
- [EEG Motor Movement/Imagery Database](https://physionet.org/content/eegmmidb/1.0.0/)
- [CHB-MIT Scalp EEG Database](https://physionet.org/content/chbmit/1.0.0/)
- [Detailed benchmark results](edf-import.csv)
- [Historical storage engine version](https://github.com/EEG-DB/eegdb-storage/tree/fd67e62)
- [Historical codec version](https://github.com/EEG-DB/eegdb-codec/tree/13dc83a)

## Applications

The EEGDB ecosystem supports the neurophysiological data lifecycle, from signal generation and acquisition to storage, retrieval, and analysis.

```mermaid
flowchart LR
    A["Simulation"]
    B["Acquisition"]
    C["Import"]
    D["Compression"]
    E["Storage"]
    F["Query"]
    G["Analysis"]

    A --> C
    B --> C
    C --> D
    D --> E
    E --> F
    F --> G
```

| Domain | Applications |
| --- | --- |
| Neuroscience | Experimental recordings, signal simulation, and event-based analysis. |
| Brain-Computer Interfaces | Neural signal acquisition, simulation, and storage. |
| Sleep Research | Long-duration PSG recording management. |
| Neural Engineering | System validation, signal compression, and algorithm testing. |
| Artificial Intelligence | Synthetic data generation and neural dataset preparation. |
| Scientific Software | Embedded signal storage and compression. |
| Research Infrastructure | Centralized neurophysiological data management. |

## Getting Started

| I want to... | Start here |
| --- | --- |
| Deploy a neural signal database | [EEGDB Server](https://github.com/EEG-DB/eeg-db#快速开始) |
| Browse and analyze recordings | [Python Client](https://github.com/EEG-DB/eegdb_client_py) |
| Embed signal storage | [Storage Engine](https://github.com/EEG-DB/eegdb-storage) |
| Compress neural signals | [Compression Library](https://github.com/EEG-DB/eegdb-codec) |
| Simulate EEG signals | [EEG Simulator](https://github.com/EEG-DB/eeg-simulator) |
| Convert recording formats | [EEG Convert](https://github.com/EEG-DB/eeg_convert) |

## Research Directions

EEGDB combines software engineering with research into neurophysiological signal representation, simulation, and data management.

Our research directions include:

- Lossless neural signal compression
- Adaptive encoding and segmentation
- Multi-channel signal correlation
- High-throughput signal storage
- Low-latency random access
- Event-oriented signal retrieval
- Physiological EEG simulation
- Neural source modeling and coupling
- Neurophysiological data interoperability
- Large-scale neural signal dataset management

Research publications, technical reports, and reproducible experiments will be shared as the project evolves.

## Community & Collaboration

EEGDB welcomes researchers, neuroscientists, software developers, and neural engineers interested in neurophysiological data infrastructure.

We welcome technical feedback, contributions, experimental results, and research collaboration.

**Official Website:** [eegdb.net](https://eegdb.net)

## Intellectual Property & Licensing

EEGDB is committed to supporting scientific research, reproducible experiments, and technological innovation while protecting intellectual property.

Patent applications have been filed for certain technologies developed within EEGDB. Related research publications and experimental results are planned.

EEGDB adopts a component-specific licensing approach.

Academic research, education, personal experimentation, and engineering collaboration are encouraged, subject to the applicable license terms.

Separate commercial authorization may be available for product integration, commercial deployment, redistribution, and hosted services where required by the applicable license.

Please refer to the `LICENSE` file in each repository for specific licensing terms. Nothing in this overview modifies rights previously granted under existing licenses.

For research collaboration, intellectual property inquiries, and commercial licensing, please visit [eegdb.net](https://eegdb.net).

---

<div align="center">

**EEGDB**

Data Infrastructure for Neurophysiology

[**eegdb.net**](https://eegdb.net)

</div>
