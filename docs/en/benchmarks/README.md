# Benchmarks

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/benchmarks/README.md)

| Measurement | Denominator or timing boundary |
| --- | --- |
| [83 EDF/BDF files](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/benchmarks/compression-results.md) | Digital sample bytes divided by full EDB bytes |
| [Writes and range queries](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/benchmarks/README.md) | Use BenchmarkStorageWriteFlush for regular writes and returned sample bytes for range throughput |
| [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/benchmarks/README.md) | Synthetic payloads and coding time |
| [Server timing method](database.md) | Request dispatch through response parsing |

Check whether headers, indexes, metadata and archives are included. Report results separately for different corpora, window sizes and timing boundaries.
