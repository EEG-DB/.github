<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](../benchmarks/README.md)

# EEGDB architecture

## System Architecture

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

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class F,G result
```

EEGDB separates application interfaces, database services, signal persistence, and compression into independent components.

Three deployment models are supported:

- **Server Mode:** Centralized recording storage, access control, and data management.
- **Embedded Mode:** Direct integration of the storage engine into scientific and engineering applications.
- **Standalone Codec:** Independent signal compression and decompression without database dependencies.

## Database Server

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

## Storage Engine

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

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class F,G,I result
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

## Query Engine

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

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class F result
```

The query engine locates relevant segments and overlapping data blocks through metadata and indexes. Segmented encoding enables selective decoding where supported.

Queries also account for active samples that have not yet been flushed to persistent storage.

This approach is designed to reduce unnecessary disk access, decompression overhead, and memory consumption.

## Compression Engine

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

## Python Client & Developer Tools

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

## Neurophysiological Data Workflow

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

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class G result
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
