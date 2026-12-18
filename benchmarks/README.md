<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md)

# EEGDB benchmarks

| Question | Evidence |
| --- | --- |
| How fast can I import and read entire recordings? | [78-file storage benchmark and downloads](storage.md) |
| How quickly can I retrieve a short interval? | [Embedded query workloads](storage.md#storage-engine-query-benchmarks) |
| How much space do compressed recordings use? | [Historical compression tests](compression.md) |
| What does a remote client experience? | [Server benchmark plan](database.md) |

Full-recording throughput uses source file bytes. Range-query throughput counts returned signal data. Server measurements also include transport and serialization. Compare results within the same workload.

## Sources

- [CAP Sleep Database](https://physionet.org/content/capslpdb/1.0.0/)
- [EEG Motor Movement/Imagery Database](https://physionet.org/content/eegmmidb/1.0.0/)
- [CHB-MIT Scalp EEG Database](https://physionet.org/content/chbmit/1.0.0/)
- [Historical storage engine version](https://github.com/EEG-DB/eegdb-storage/tree/fd67e62)
- [Historical codec version](https://github.com/EEG-DB/eegdb-codec/tree/13dc83a)
- [Storage Benchmark Guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/BENCHMARK.md)
- [Database Testing Guide](https://github.com/EEG-DB/eeg-db/blob/main/docs/TESTING.md)

- [Sleep-EDF Expanded](https://physionet.org/content/sleep-edfx/1.0.0/)
