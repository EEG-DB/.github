<div align="center">

# EEGDB

### Data Infrastructure for Neurophysiology

**Simulate · Store · Compress · Query · Explore**

Building efficient and reliable infrastructure for neural signal data.

[Official Website](https://eegdb.net) · [Quick Start](https://github.com/EEG-DB/eeg-db#快速开始) · [Documentation](https://github.com/EEG-DB/eeg-db/tree/main/docs)

</div>

---

## About EEGDB

EEGDB is a research-driven data infrastructure project focused on electroencephalography (EEG), magnetoencephalography (MEG), and neurophysiological signals.

Neurophysiological recordings present unique challenges, including high sampling rates, multiple channels, long recording durations, heterogeneous data types, and complex experimental metadata.

EEGDB addresses these challenges through specialized database systems, storage engines, adaptive compression algorithms, and physiological signal simulation tools.

Our mission is to bridge neuroscience research and software engineering by building efficient, reliable, and reusable infrastructure for neurophysiological data.

# 1. EEGDB Database

EEGDB is a specialized time-series database designed for neurophysiological signals.

Unlike general-purpose time-series databases, EEGDB is designed around continuous multi-channel recordings, signal fidelity, channel-specific sampling rates, experimental events, and selective waveform retrieval.

## 1.1 Database Ecosystem

| Project | Description |
| --- | --- |
| [**eeg-db**](https://github.com/EEG-DB/eeg-db) | Neurophysiological time-series database server. |
| [**eegdb-storage**](https://github.com/EEG-DB/eegdb-storage) | Embeddable storage engine for compressed neural signal data. |
| [**eegdb-codec**](https://github.com/EEG-DB/eegdb-codec) | Adaptive signal compression and decompression library. |
| [**eegdb_client_py**](https://github.com/EEG-DB/eegdb_client_py) | Python SDK, desktop application, CLI, and notebook integration. |

Each component can be used independently or as part of the complete EEGDB database system.

## 1.2 Key Features

| Feature | Description |
| --- | --- |
| Signal-oriented Storage | Designed for high-sampling-rate, multi-channel, and long-duration recordings. |
| Adaptive Compression | Signal-aware encoding with support for lossless preservation of digital samples. |
| Random Access | Retrieve selected channels and time intervals without loading entire recordings. |
| Event-based Queries | Query experimental events and extract corresponding signal epochs. |
| Streaming Ingestion | Continuous sample writes and offline recording imports. |
| Mixed Sampling Rates | Support channels with different sampling rates within a recording. |
| Metadata Management | Manage recordings, channels, acquisition information, and experimental attributes. |
| Data Quality Management | Signal quality inspection, annotations, and integrity verification. |
| Flexible Deployment | Standalone database server and embeddable storage engine. |
| Cross-language Integration | Go, Python, C, and .NET interfaces across the ecosystem. |

## 1.3 System Architecture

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
    A -.->|"Embedded API"| D
    B -->|"HTTP / TCP"| C
    B -.->|"Local Access"| D
    C --> D
    D --> E
    D --> F
    D --> G
```

EEGDB separates application interfaces, database services, signal persistence, and compression into independent components.

Three deployment models are supported:

- **Server Mode:** Centralized recording storage, access control, and data management.
- **Embedded Mode:** Direct integration of the storage engine into scientific and engineering applications.
- **Standalone Codec:** Independent signal compression and decompression without database dependencies.

## 1.4 Database Server

[eeg-db](https://github.com/EEG-DB/eeg-db) provides network-accessible database services for neurophysiological recordings.

### Server Capabilities

- HTTP REST API
- TCP binary protocol
- Multi-database management
- Authentication and access control
- Recording and channel management
- Continuous sample ingestion
- Event and epoch queries
- Signal retrieval and export
- Server-side signal analysis
- Background tasks
- Data integrity verification
- Quality annotation management

The server enables multiple applications and research users to access centrally managed neurophysiological data.

## 1.5 Storage Engine

[eegdb-storage](https://github.com/EEG-DB/eegdb-storage) is an embeddable storage engine designed for compressed, indexed neurophysiological signal storage.

### Storage Architecture

```mermaid
flowchart TD
    A["Continuous Samples"]
    B["Write-Ahead Log"]
    C["MemTable"]
    D["Flush"]
    E["Adaptive Compression"]
    F[("EDB Segments")]
    G[("SQLite Metadata")]
    H["Compaction"]
    I["Query Engine"]

    A --> B
    A --> C
    C --> D
    D --> E
    E --> F
    D --> G
    F --> H
    H --> F
    G --> I
    F --> I
    C --> I
```

### Storage Capabilities

- Write-ahead logging and recovery
- In-memory sample buffering
- LSM-inspired storage architecture
- Immutable EDB segments
- Fixed and adaptive storage windows
- Block-level indexing
- Channel-level random access
- Segmented signal decoding
- Background compaction
- Metadata management through SQLite
- Configurable cold storage
- Go, C, Python, and .NET interfaces

The storage engine is designed to balance write throughput, compression efficiency, query performance, and reliable persistence.

## 1.6 Query Engine

Neurophysiological research often requires access to a small portion of a long recording.

For example, a researcher analyzing a nine-hour sleep recording may only need a few EEG channels within a 30-second interval surrounding a specific event.

EEGDB retrieves the relevant signal blocks instead of loading and decoding the entire recording.

### Query Capabilities

| Query Type | Description |
| --- | --- |
| Time Range | Retrieve samples within a specified time interval. |
| Sample Index | Retrieve samples by their original sample indices. |
| Single Channel | Read an individual channel independently. |
| Multi-channel | Retrieve multiple selected channels. |
| Batch Query | Retrieve multiple channel ranges in a single API call. |
| Event Query | Retrieve experimental events and annotations. |
| Epoch Retrieval | Extract signal windows around selected events. |
| Metadata Query | Search recordings using acquisition metadata and attributes. |

### Query Execution

```mermaid
flowchart LR
    A["Query Request"]
    B["Study & Channel Lookup"]
    C["Segment Index"]
    D["Relevant Blocks"]
    E["Selective Decoding"]
    F["Signal Samples"]

    A --> B --> C --> D --> E --> F
```

The query engine locates relevant segments and overlapping data blocks through metadata and indexes. Segmented encoding enables selective decoding where supported.

Queries also account for active samples that have not yet been flushed to persistent storage.

This approach is designed to reduce unnecessary disk access, decompression overhead, and memory consumption.

## 1.7 Compression Engine

[eegdb-codec](https://github.com/EEG-DB/eegdb-codec) is a specialized compression and decompression library for neurophysiological signals and experimental events.

Neural signals exhibit temporal correlations, varying statistical characteristics, and potential dependencies between channels.

EEGDB Codec explores these characteristics through adaptive compression strategies.

### Compression Capabilities

- Differential and predictive encoding
- Rice coding and bit packing
- Gorilla-style encoding
- FLAC and WavPack integration
- LZ4 and Zstandard integration
- Adaptive encoding strategy selection
- Multi-channel compression
- Shared entropy models
- Block-based and segmented encoding
- Range-based decoding
- Lossless integer sample compression

### Compression Modes

| Mode | Design Objective |
| --- | --- |
| `fast` | Prioritize encoding throughput. |
| `balanced` | Balance compression efficiency and computational cost. |
| `smallest` | Prioritize compression efficiency. |

The codec can be integrated independently into neural recording systems, scientific applications, and other storage engines.

## 1.8 Python Client & Developer Tools

[eegdb_client_py](https://github.com/EEG-DB/eegdb_client_py) provides Python-based access to the EEGDB ecosystem.

It includes:

- Python client interfaces
- Command-line tools
- Desktop graphical application
- Notebook integration
- Recording import and export
- Waveform visualization
- Event and epoch retrieval
- PSD and ERP previews
- Signal quality inspection
- Resumable uploads
- Local embedded storage access

### Data Interoperability

| Format or Standard | Description |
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

## 1.9 Performance & Benchmarks

EEGDB focuses on multiple dimensions of database performance:

- Compression efficiency
- Write and import throughput
- Random-access latency
- Sequential read throughput
- Multi-channel query performance
- Encoding and decoding performance
- Memory consumption
- Concurrent database access

### Clinical Sleep Recording Benchmark

Lossless storage benchmark using `nfle1.edf`, a clinical polysomnography recording from the PhysioNet CAP Sleep Database.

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

```
Original Samples  ████████████████████  100.00%
EEGDB             ██████                 30.07%
```

The benchmark uses a fixed 120-second window, the `smallest` encoding mode, and disabled shared Huffman coding.

### Public EEG Dataset Benchmarks

Historical benchmarks across 75 complete EEG recordings from two publicly available datasets.

| Dataset | Recordings | Fast | Balanced | Smallest |
| --- | ---: | ---: | ---: | ---: |
| EEG Motor Movement/Imagery | 70 | 49.82% | 42.65% | 40.07% |
| CHB-MIT Scalp EEG | 5 | 48.73% | 41.55% | 40.63% |
| **Overall** | **75** | **49.21%** | **42.03%** | **40.39%** |

### Import Throughput

| Mode | Compressed EDB | Complete Database | Import Throughput |
| --- | ---: | ---: | ---: |
| Fast | 185.30 MB | 197.24 MB | **93.2 MB/s** |
| Balanced | 158.28 MB | 170.22 MB | 13.0 MB/s |
| Smallest | 152.09 MB | 164.03 MB | 12.4 MB/s |

All recordings were verified through sample-by-sample readback.

Compressed sizes are measured relative to the original digital sample bytes. EDB sizes include compressed samples, block headers, and indexes.

Complete database sizes additionally include metadata and other storage overhead.

### Storage Engine Query Benchmarks

The storage benchmark suite measures persisted signal retrieval through the storage API independently of network transport.

| Workload | Description |
| --- | --- |
| Full Read | Read all persisted channels. |
| Single-channel Range | Retrieve a one-second window from one channel. |
| Multi-channel Range | Retrieve a one-second window from all channels. |
| Batch Range | Retrieve multiple channel ranges through a single API call. |
| Open–Read–Close | Open a database, retrieve a signal window, and close the database. |

The benchmark suite supports INT16, INT24, and Float64 signal workloads, as well as real EDF/BDF recordings.

The default synthetic read workload contains four channels sampled at 512 Hz for 16 seconds.

Query measurements include:

- Operation latency
- Returned signal throughput
- Memory allocation per operation
- Allocation count per operation

Run the storage query benchmarks from the `eegdb-storage` repository:

```bash
python3 scripts/benchmark.py \
  --output /tmp/storage-reads \
  --filter '^BenchmarkStorageRead' \
  --count 5 \
  --benchtime 500ms
```

Storage window configurations can also be evaluated:

```bash
python3 scripts/benchmark.py \
  --input /data/record.edf \
  --flush-window auto \
  --filter '^BenchmarkStorage(WriteFlush|Read)$' \
  --output /tmp/storage-auto
```

Standard persisted-read benchmarks use warmed caches. Results should not be interpreted as cold-disk access performance.

See the [Storage Benchmark Guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md) for benchmark configuration, workload definitions, and measurement methodology.

### Database Server Query Performance

End-to-end database performance should be evaluated separately from embedded storage performance.

Server-side evaluation focuses on the following workloads:

| Workload | Evaluation Metrics |
| --- | --- |
| Single-channel Query | Response latency and throughput |
| Multi-channel Query | Response latency and returned sample throughput |
| Long-duration Retrieval | Throughput and peak memory consumption |
| Event-based Retrieval | Event lookup and epoch extraction latency |
| Concurrent Queries | Queries per second, P50, P95, and P99 latency |
| Concurrent Reads and Writes | Query latency and ingestion throughput |
| HTTP/TCP Transport | End-to-end latency and network throughput |

These workloads include database processing, authentication where applicable, serialization, and network transport.

Server-side latency and concurrency results will be published following reproducible performance measurements.

### Benchmark Resources

- [CAP Sleep Database](https://physionet.org/content/capslpdb/1.0.0/)
- [EEG Motor Movement/Imagery Database](https://physionet.org/content/eegmmidb/1.0.0/)
- [CHB-MIT Scalp EEG Database](https://physionet.org/content/chbmit/1.0.0/)
- [Detailed historical benchmark results](edf-import.csv)
- [Historical storage engine version](https://github.com/EEG-DB/eegdb-storage/tree/fd67e62)
- [Historical codec version](https://github.com/EEG-DB/eegdb-codec/tree/13dc83a)
- [Storage Benchmark Guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md)
- [Database Testing Guide](https://github.com/EEG-DB/eeg-db/blob/main/docs/TESTING.md)

Benchmark results depend on signal characteristics, hardware, software versions, cache conditions, and encoding configurations.

## 1.10 Getting Started

| I want to... | Start here |
| --- | --- |
| Deploy a neural signal database | [EEGDB Server](https://github.com/EEG-DB/eeg-db#快速开始) |
| Embed signal storage | [Storage Engine](https://github.com/EEG-DB/eegdb-storage#快速使用) |
| Compress neural signals | [Compression Library](https://github.com/EEG-DB/eegdb-codec) |
| Import and browse recordings | [Python Client](https://github.com/EEG-DB/eegdb_client_py) |
| Run performance benchmarks | [Storage Benchmarks](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md) |

---

# 2. EEG Simulator

[**EEG Simulator**](https://github.com/EEG-DB/eeg-simulator) is a physiology-based EEG simulation and visualization application built with MNE-Python and PyQt6.

Instead of generating synthetic waveforms directly at the electrode level, EEG Simulator supports modeling cortical signal sources and projecting their activity onto scalp electrodes through EEG forward models.

It provides a configurable environment for neural signal simulation, algorithm development, neuroscience education, and brain-computer interface research.

## 2.1 Simulation Architecture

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

## 2.2 Key Features

| Feature | Description |
| --- | --- |
| Anatomical Modeling | Source spaces, cortical surfaces, BEM models, and EEG forward solutions. |
| Cortical Sources | Define signal sources using dipoles, cortical patches, and anatomical regions. |
| Signal Generation | Oscillations, ERP, Gaussian waveforms, transient signals, and custom waveforms. |
| Source Coupling | Linear, nonlinear, delayed, and geometry-weighted interactions. |
| Electrode Configuration | Configurable electrode montages and output channels. |
| Noise & Artifacts | White, pink, brown, 1/f, power-line, EOG, EMG, and ECG noise. |
| Real-time Visualization | Multi-channel waveforms, FFT spectra, and scalp topographic maps. |
| Data Export | EDF and FIF file export. |
| Live Streaming | Real-time signal streaming through LSL. |
| Project Management | Save and reuse simulation configurations. |

## 2.3 Anatomical Model & Forward Modeling

Configure anatomical models, cortical source spaces, electrode montages, and EEG forward solutions.

![Model Preparation](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/model.png)

## 2.4 Cortical Signal Sources

Create configurable cortical signal sources and define their temporal activity, spatial distribution, and interactions.

![Cortical Signal Sources](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/source.png)

## 2.5 Real-time Visualization

Visualize simulated EEG through multi-channel waveforms, frequency spectra, and scalp topographic maps.

![Real-time Visualization](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/realtime.png)

## 2.6 Research Applications

- EEG signal processing algorithm validation
- Brain-computer interface experiments
- EEG source localization research
- Functional connectivity experiments
- ERP and oscillatory activity simulation
- Noise and artifact removal evaluation
- Synthetic EEG dataset generation
- Neural engineering system validation
- Neuroscience education

[Explore EEG Simulator](https://github.com/EEG-DB/eeg-simulator)

---

# 3. Research & Engineering Tools

In addition to the database and simulation systems, EEGDB explores tools for neurophysiological data interoperability.

| Project | Description |
| --- | --- |
| [eeg_convert](https://github.com/EEG-DB/eeg_convert) | A project focused on neurophysiological data format conversion. |

# 4. Neurophysiological Data Workflow

The EEGDB ecosystem is designed to support the neurophysiological data lifecycle, from signal generation and acquisition to storage, retrieval, and analysis.

```mermaid
flowchart LR
    A["Signal Simulation"]
    B["Signal Acquisition"]
    C["Data Import"]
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
| Neuroscience | Experimental recording management, simulation, and event-based analysis. |
| Brain-Computer Interfaces | Signal acquisition, simulation, and experimental data storage. |
| Sleep Research | Long-duration PSG storage and selective signal retrieval. |
| Neural Engineering | System validation, compression, and algorithm development. |
| Artificial Intelligence | Synthetic data generation and neural signal dataset preparation. |
| Scientific Software | Embedded signal storage and compression. |
| Research Infrastructure | Centralized neurophysiological data management. |

# 5. Research Directions

EEGDB combines software engineering with research into neurophysiological signal representation, simulation, and data management.

### Neural Signal Storage

- Specialized storage architectures for neurophysiological signals
- High-throughput continuous signal ingestion
- Low-latency random access
- Large-scale neural signal dataset management
- Event-oriented signal retrieval

### Neural Signal Compression

- Lossless neural signal compression
- Adaptive encoding and segmentation
- Multi-channel signal correlation
- Compression-aware random access
- Computationally efficient encoding and decoding

### Neural Signal Simulation

- Physiological EEG simulation
- Cortical source modeling
- Neural source coupling
- Synthetic EEG dataset generation
- Noise and artifact modeling

Research publications, technical reports, and reproducible experimental results will be shared as the project evolves.

# 6. Community & Collaboration

EEGDB welcomes researchers, neuroscientists, software developers, and neural engineers interested in neurophysiological data infrastructure.

We welcome technical feedback, contributions, performance evaluations, reproducible experiments, and research collaboration.

**Official Website:** [eegdb.net](https://eegdb.net)

# 7. Intellectual Property & Licensing

EEGDB is committed to supporting scientific research, reproducible experiments, and technological innovation while protecting intellectual property.

Patent applications have been filed for certain technologies developed within EEGDB. Related research publications and reproducible experimental results are planned.

EEGDB adopts a component-specific licensing approach.

Academic research, education, personal experimentation, and engineering collaboration are encouraged, subject to the applicable license terms.

Separate commercial authorization may be available for product integration, commercial deployment, redistribution, and hosted services where required by the applicable license.

Please refer to the `LICENSE` file in each repository for specific licensing terms. Nothing in this overview modifies rights previously granted under existing licenses.

For research collaboration, intellectual property inquiries, and commercial licensing, please visit our official website.

---

<div align="center">

**EEGDB**

Data Infrastructure for Neurophysiology

[**eegdb.net**](https://eegdb.net)

</div>
