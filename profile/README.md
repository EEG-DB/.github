<div align="center">

<h1><img width="528" src="assets/eegdb-logo.png" alt="EEGDB — From Neurons to Data."></h1>

EEGDB turns neural recordings into searchable signals, reviewed annotations and reproducible datasets for research and AI.

[Website](https://eegdb.net) · [Quick Start](https://github.com/EEG-DB/eeg-db#快速开始) · [Documentation](https://github.com/EEG-DB/.github/blob/main/README.md) · [Benchmarks](https://github.com/EEG-DB/.github/blob/main/benchmarks/README.md) · [Roadmap](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md)

</div>

<img width="100%" src="assets/highlights.svg" alt="Smallest achieved 3.01× lossless compression. Fast imported at 260.88 MB/s and read at 411.29 MB/s across 78 public EDF recordings.">

**Embedded storage benchmark** · 10-second storage windows, OS cache enabled. **Smallest** achieved 3.01× compression. **Fast** reached 260.88 MB/s on import and 411.29 MB/s on full reads. [Compare all three profiles](#storage--query-performance).

## Neural Data Lifecycle

Start with a recorded EEG or MEG signal, or [simulate one from cortical sources](https://github.com/EEG-DB/.github/blob/main/docs/simulation.md). [Organize recordings and review labels](https://github.com/EEG-DB/.github/blob/main/docs/platform.md), then [retrieve the same channels and time windows](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md) for each experiment.

<img width="100%" src="assets/data-lifecycle.svg" alt="Acquisition → Format conversion → Compression and storage → Data management → Annotation and quality control → Dataset construction → Query and analysis → External AI training">

## Project Ecosystem

### Core infrastructure

<table>
<tr>
<td width="50%" valign="top"><img src="assets/icons/server.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eeg-db"><strong>eeg-db</strong></a><br>Neurophysiological database server with HTTP and TCP access.</td>
<td width="50%" valign="top"><img src="assets/icons/storage.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eegdb-storage"><strong>eegdb-storage</strong></a><br>Embedded storage engine for Go, C, Python and C# (.NET).</td>
</tr>
<tr>
<td width="50%" valign="top"><img src="assets/icons/codec.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eegdb-codec"><strong>eegdb-codec</strong></a><br>Adaptive compression and decoding for signals and events.</td>
<td width="50%" valign="top"><img src="assets/icons/client.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eegdb_client_py"><strong>eegdb_client_py</strong></a><br>Python SDK, desktop application, CLI and notebook tools.</td>
</tr>
</table>

### Supporting tools

<table>
<tr>
<td width="50%" valign="top"><img src="assets/icons/sim.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eeg-simulator"><strong>eeg-simulator</strong></a><br>Physiology-based EEG simulation and visualization.</td>
<td width="50%" valign="top"><img src="assets/icons/convert.svg" width="28" alt=""><br><a href="https://github.com/EEG-DB/eeg_convert"><strong>eeg_convert</strong></a><br>Format conversion for EDF, BDF and CDT recordings.</td>
</tr>
</table>

## System Architecture

Use the server for shared studies or [embed the storage engine](https://github.com/EEG-DB/eegdb-storage#快速使用) directly in a local application.

<img width="100%" src="assets/architecture.svg" alt="Clients reach EEGDB Server via HTTP or TCP. Local applications use the embedded API. Both paths use the storage engine, SQLite metadata, EEGDB Codec and indexed EDB segments.">

[Explore storage, query execution and compression →](https://github.com/EEG-DB/.github/blob/main/docs/architecture.md)

## Storage & Query Performance

The December 16, 2026 embedded benchmark imported 78 public EDF recordings (1,014.02 MB) and read every channel after reopening the database. Digital samples were verified after timing.

| Compression profile | Import (MB/s) | Full read (MB/s) | EDB size (MB) | Compression ratio |
| --- | ---: | ---: | ---: | ---: |
| Fast | 260.88 | 411.29 | 513.92 | 1.97× |
| Balanced | 75.97 | 202.14 | 349.24 | 2.90× |
| Smallest | 33.99 | 114.20 | 336.88 | 3.01× |

<img width="100%" src="assets/performance.svg" alt="File size, lossless ratio, import and full-read rates by profile. Values appear in the table above.">

Throughput divides total source bytes by the sum of per-file median times across three runs. The OS cache remained enabled. File sizes compare the source EDF files with the resulting EDB segments.

[Download the 78 recordings and reproduce the test](https://github.com/EEG-DB/.github/blob/main/benchmarks/storage.md) · [Compression results](https://github.com/EEG-DB/.github/blob/main/benchmarks/compression.md) · [Server test plan](https://github.com/EEG-DB/.github/blob/main/benchmarks/database.md)

**Planned query benchmarks** · Time-range query latency, channel-selective query latency, random window reads, batch window queries and concurrent queries require separate measurements.

## Research & AI Integration

In a sleep study, keep all nights from each participant in one partition. Freeze the recordings with their published sleep scores, then reuse the snapshot ID to retrieve the same 30-second windows across experiments.

| Research task | How EEGDB supports it |
| --- | --- |
| Store long recordings | Import EDF files or stream samples into compressed, indexed storage. |
| Organize a cohort | [Link recordings to verified subjects](https://github.com/EEG-DB/eeg-db/blob/main/docs/PEOPLE.md) and review possible identity matches. |
| Review incoming data | Inspect [signal quality](https://github.com/EEG-DB/eeg-db/blob/main/docs/QUALITY.md) and [check for duplicate files and waveforms](https://github.com/EEG-DB/eeg-db/blob/main/docs/DUPLICATES.md). |
| Resolve scoring disagreements | Collect [independent annotations](https://github.com/EEG-DB/eeg-db/blob/main/docs/ANNOTATIONS.md), run blinded review and publish consensus labels. |
| Prepare an experiment | [Split by subject and freeze a dataset](https://github.com/EEG-DB/eeg-db/blob/main/docs/DATASETS.md) with optional published label revisions. |
| Retrieve signals | [Batch windows across recordings](https://github.com/EEG-DB/eeg-db/blob/main/docs/windows.md) by sample index or time, with optional physical unit conversion. |

[Follow a study from import to publication →](https://github.com/EEG-DB/.github/blob/main/docs/platform.md)

### AI training pipelines

```mermaid
flowchart TD
    A["Versioned dataset snapshot"] --> B["Select a subject partition"]
    B --> C["Batch signal windows over HTTP"]
    C --> D["External training or analysis"]
```

Request up to 256 windows per HTTP call, subject to server sample limits. [See a two-recording HTTP request and how to handle gaps →](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md)

Use the [Swagger specification](https://github.com/EEG-DB/eeg-db/blob/main/docs/swagger.json) to build tools around authorized queries.

**Planned integrations** · A read-only MCP server and a PyTorch DataLoader are [proposals with no scheduled release](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md).

## EEG Simulator

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator) models cortical sources and projects their activity onto scalp electrodes using EEG forward models. Researchers can vary source activity and noise to test signal processing algorithms under controlled conditions.

### Anatomical Modeling

![Anatomical Modeling](assets/model.png)

### Cortical Signal Sources

![Cortical Signal Sources](assets/source.png)

### Real-time EEG Visualization

![Real-time EEG Visualization](assets/realtime.png)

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
