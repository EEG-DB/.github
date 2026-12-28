# EEGDB

[简体中文](README.md) · [Get started](docs/en/get-started/README.md) · [Documentation](#documentation) · [Architecture](docs/en/architecture/README.md)

**EEGDB is a database for EEG, MEG and multichannel physiological signals.** Inspect an overnight recording locally, collect independent reviews and read training windows from a fixed version of the signals and labels.


## Components and architecture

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

One process owns each database directory. Studio embeds Storage locally or connects to Server as a client. Team members exchange Protobuf messages over TLS on TCP. The HTTP interface is disabled by default.

## Quick start

### Inspect a recording on the desktop

1. Follow the [Studio build guide](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试) on macOS with Studio, Storage and Codec side by side. Launch `run.command` after building.
2. Create a local database by selecting a parent directory, name and storage settings. To reopen one, select the database directory itself.
3. Select an EDF or BDF file in the database view. Verify channels, rates and duration before confirming import. Wait for `ready` and double-click the study to view waveforms.

If you need a test file, [simulate a recording](docs/en/simulation/README.md). After import, [check event and label positions](docs/en/tutorials/first-recording.md).

### Verify a gap with Python

Install the Storage wheel for Python 3.10+ using the [installation guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/get-started/installation.md). This example writes two runs of samples, closes and reopens the database, then removes the temporary directory on exit.

<!-- run -->
```python
from tempfile import TemporaryDirectory
from eegdb_storage import Storage

with TemporaryDirectory() as path:
    with Storage(path) as db:
        db.create_study(dict(study_id="night-1", channels=[
            dict(channel_id=0, label="C3", sample_rate=256, data_type=1)
        ]))
        db.write_int16("night-1", 0, 0, [0] * (10 * 256))
        db.write_int16("night-1", 0, 11 * 256, [12] * (19 * 256))
        db.flush("night-1")

    with Storage(path) as db:
        window, = db.read_windows([dict(
            study_id="night-1", channels=[0], start_us=0, end_us=30_000_000
        )])
        channel, = window["channels"]
        spans = [(s["start"], s["end"]) for s in channel["spans"]]
        assert spans == [(0, 2560), (2816, 7680)]
        assert channel["samples"][0] == 0
        assert channel["sample_count"] == 7424
        print(channel["sample_count"], spans)
```

```text
7424 [(0, 2560), (2816, 7680)]
```

At 256 Hz, 30 seconds span 7,680 positions. The first 2,560 zeros are valid. Positions 2,560 through 2,815 are missing. Place the returned values in the two spans to restore the timeline. See [Build a mask from compact samples](docs/en/tutorials/windows.md).

### Connect to a shared database over TCP

Build and start the service with the [Server guide](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/get-started/README.md). Create the initial administrator when prompted and grant `demo` write access to the test database. In a second terminal at the `eeg-db` root on the same host, run the following command.

```bash
go run ./examples/tcp/go -user demo -database default
```

The example verifies `localhost:8081` with the local CA, prompts for a password and writes and reads synthetic data. Each run leaves a new study in the database. A [Python TCP client](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/clients/python.md) is also available.

## Choose a deployment

| Scenario | Directory owner | Access control | Recovery |
| --- | --- | --- | --- |
| Custom analysis | Process embedding Storage | File permissions and application identity | Restore a standalone database and check a known window in a temporary directory |
| Individual review | Studio | Current operating system user | Close the current database and open the restored directory |
| Team access | Server | Individual accounts, database grants and auditing | Coordinate database and Catalog recovery and restore accounts and service settings separately |

### Switch tools on one machine

When you create a database in Studio, select a parent directory and a name. For example, `~/research` and `sleep` produce `~/research/sleep`. To open it in a script, let Studio release the directory first. Open the same path with Storage. Close the instance before reopening the local database in Studio.

Storage windows control how samples are organized on disk. Research windows select the interval to read. A database created with Studio’s default 60-second storage windows can still serve a 30-second query from second 45 to second 75.

### Hand off studies to a team

Keep source files and a local backup. Connect to the destination service and reimport the original recordings. Verify the mapping between old and new study IDs and confirm person assignments. Transfer selected annotations as JSON and review timing and signal revisions before republishing. The original database retains its snapshot history.

[Deployment and backup](docs/en/deployment/README.md) · [Handoff checklist](docs/en/workflows/handoff.md)

## Data model

| Object | Example | Check |
| --- | --- | --- |
| Study | `night-2` | One person can have multiple studies |
| Channel | C3 at 256 Hz | IDs are scoped to the study and zero is valid |
| Event | Stimulus onset | Subtract the recording origin from acquisition time |
| Quality mark | Poor electrode contact | Locate by channel sample index |
| Annotation | 30-second sleep epoch | Use relative microseconds and retain set ID and revision |
| Snapshot | `sleep/v1` | Save the unique `snapshot_id` and member splits |

## Signal storage and reads

Storage keeps metadata in SQLite. Regular writes go through the WAL and MemTables before flushing to indexed EDB segments. Codec encodes blocks according to sample type. A custom container must retain the actual algorithm ID, sample type and count for decoding.

Locate blocks by channel and range. Read digital samples for an exact comparison. Check calibration and units before comparing amplitudes. For mixed rates, request the same interval in separate rate groups and check coverage independently.

[Payload formats](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/formats/README.md) · [Read path](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/internals/read-path.md) · [Batch queries](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/query-data/batch-read.md)

## From review to training

1. **Import a recording.** Store each night as a study. Verify channels, units and time origin and keep acquisition events.
2. **Inspect waveforms.** Align channels with different sampling rates and use coverage spans to distinguish zeros from gaps.
3. **Publish labels.** Two readers submit independently. A reviewer resolves disagreements and publishes a versioned consensus.
4. **Split the cohort.** Keep all nights from each person in one split, check duplicate signals and freeze the selected revisions.
5. **Repeat an experiment.** Read the same windows by snapshot ID and use saved masks and preprocessing settings in an external training pipeline.

Display filters and re-referencing affect what readers see in Studio. Record the montage and filters for comparison. Frozen copies include signals and selected published labels. Preserve acquisition events and quality records separately when an experiment depends on them.

[Sleep staging](docs/en/tutorials/sleep-staging.md) · [Consensus review](docs/en/workflows/review.md) · [Pre-training checks](docs/en/tutorials/training.md)

## Performance measurements

The [Storage lossless compression study](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/benchmarks/compression-results.md) covers 79 EDF and 4 BDF files. Each setting used the same inputs and a 10-second cap on dynamic windows. The ratio divides original digital sample bytes by total EDB segment bytes.

| Compression setting | EDB size | Compression ratio |
| --- | ---: | ---: |
| Fast | 551.940 MB | 1.928× |
| Balanced | 371.992 MB | 2.861× |
| Smallest | 360.080 MB | 2.956× |

Include metadata, logs and snapshots when budgeting disk space. See [Benchmarks](docs/en/benchmarks/README.md) for write, range query and codec measurements.

## Documentation

| Chapter | Topics |
| --- | --- |
| [Get started](docs/en/get-started/README.md) | Choose desktop, embedded or shared access |
| [Components](docs/en/overview/README.md) | Pick dependencies for an application |
| [Architecture](docs/en/architecture/README.md) | Trace a write and a read |
| [Data model](docs/en/concepts/README.md) | Align timestamps, samples and labels |
| [Deployment and backup](docs/en/deployment/README.md) | Configure storage and verify recovery |
| [Workflows](docs/en/workflows/README.md) | Hand off studies and collect independent reviews |
| [Research](docs/en/research/README.md) | Verify identities, resolve duplicates and publish versions |
| [Integration](docs/en/integration/README.md) | Select bindings, protocols and read operations |
| [Tutorials](docs/en/tutorials/README.md) | Go from a recording to repeatable training inputs |
| [Simulation](docs/en/simulation/README.md) | Generate a reference signal |
| [Benchmarks](docs/en/benchmarks/README.md) | Compare file sizes and embedded I/O |
| [Resources](docs/en/resources/README.md) | Find manuals and API references |

## Development and licensing

[Contribute documentation](docs/en/contributing.md) · [Storage development](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/contributing.md) · [Server development](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/contributing.md) · [Codec development](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/contributing.md)

Check each component’s license files for terms of use and distribution. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
