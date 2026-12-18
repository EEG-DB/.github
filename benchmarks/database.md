<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](README.md)

# Server benchmark plan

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

[Database testing guide](https://github.com/EEG-DB/eeg-db/blob/main/docs/TESTING.md)
