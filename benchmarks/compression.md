<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](README.md)

# Historical compression benchmarks

These runs used different recordings and settings from the [78-file storage benchmark](storage.md). The percentages in the 75-recording table show compressed size relative to original digital sample bytes.

## Clinical Sleep Recording Benchmark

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

## Public EEG Dataset Benchmarks

Historical benchmarks across 75 complete EEG recordings from two publicly available datasets.

| Dataset | Recordings | Fast | Balanced | Smallest |
| --- | ---: | ---: | ---: | ---: |
| EEG Motor Movement/Imagery | 70 | 49.82% | 42.65% | 40.07% |
| CHB-MIT Scalp EEG | 5 | 48.73% | 41.55% | 40.63% |
| **Overall** | **75** | **49.21%** | **42.03%** | **40.39%** |

## Import Throughput

| Mode | Compressed EDB | Complete Database | Import Throughput |
| --- | ---: | ---: | ---: |
| Fast | 185.30 MB | 197.24 MB | **93.2 MB/s** |
| Balanced | 158.28 MB | 170.22 MB | 13.0 MB/s |
| Smallest | 152.09 MB | 164.03 MB | 12.4 MB/s |

All recordings were verified through sample-by-sample readback.

Compressed sizes are measured relative to the original digital sample bytes. EDB sizes include compressed samples, block headers, and indexes.

Complete database sizes additionally include metadata and other storage overhead.

- [Historical storage engine version](https://github.com/EEG-DB/eegdb-storage/tree/fd67e62)
- [Historical codec version](https://github.com/EEG-DB/eegdb-codec/tree/13dc83a)
