# Architecture

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/architecture/README.md)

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

## Trace an import

1. Studio parses the file and previews channels and events. After confirmation it writes through a local binding or TCP. Server checks credentials, database grants and request limits for remote writes.
2. Storage tracks metadata and progress. Signals pass through the WAL and MemTables. On flush, Codec encodes blocks for indexed EDB segments.
3. Verify `ready` and actual coverage after import. Team deployments link people through a shared Catalog. Standalone databases use their own registry.

## Trace a waveform read

The client specifies a study, channels and range. Live reads must account for pending writes. Snapshot reads locate archived signals by ID. Storage finds and decodes the relevant blocks and returns samples with coverage. Studio applies montage and display settings to render the trace.

[Storage read path](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/internals/read-path.md) · [Server request handling](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/internals/architecture.md) · [Codec formats](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/formats/README.md)
