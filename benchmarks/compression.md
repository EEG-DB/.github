# 无损压缩体积 / Lossless compression sizes

分别列出单份睡眠记录与两组公开 EEG 文件的测量。压缩占比为 EDB 大小除以原始数字样本字节数。EDB 包含数据块、头和索引。数据库目录还包括元数据等文件。读回时逐样本核对。

睡眠记录为 PhysioNet CAP Sleep Database 的 `nfle1.edf`，包含 22 个通道，其中 13 个为 EEG。采用固定 120 秒窗口、Smallest 档位，关闭共享 Huffman。75 份公开记录的表格按数据集列出三种档位的占比。与[整文件基准](storage.md)比较时注意两者分母不同。

## 睡眠记录 / Sleep recording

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

## 公开记录 / Public EEG

| Dataset | Recordings | Fast | Balanced | Smallest |
| --- | ---: | ---: | ---: | ---: |
| EEG Motor Movement/Imagery | 70 | 49.82% | 42.65% | 40.07% |
| CHB-MIT Scalp EEG | 5 | 48.73% | 41.55% | 40.63% |
| **Overall** | **75** | **49.21%** | **42.03%** | **40.39%** |

## 75 份记录的导入 / Importing 75 recordings

| Mode | Compressed EDB | Complete Database | Import Throughput |
| --- | ---: | ---: | ---: |
| Fast | 185.30 MB | 197.24 MB | **93.2 MB/s** |
| Balanced | 158.28 MB | 170.22 MB | 13.0 MB/s |
| Smallest | 152.09 MB | 164.03 MB | 12.4 MB/s |

## English

These measurements cover one CAP sleep recording and a separate collection of 75 public EEG recordings. Percentages divide EDB bytes by original digital sample bytes. EDB includes blocks, headers and indexes. Complete database sizes include metadata and other files. Digital samples were checked individually.

The CAP recording `nfle1.edf` has 22 channels including 13 EEG channels. It used fixed 120-second windows, Smallest and no shared Huffman. The public corpus table lists size percentages by dataset. The 78-file benchmark uses source file bytes as its denominator.
