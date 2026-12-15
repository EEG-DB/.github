# EEGDB

**面向脑电（EEG）和脑磁（MEG）的时序数据库，支持无损压缩、按通道读取波形和按事件提取 Epoch。**

一段整夜的睡眠记录里，研究者可能只关心某次觉醒前后 30 秒的波形。用 EEGDB，可以先查询事件，再指定通道和时间范围。存储引擎通过索引找到相关数据块，按需解码，避免每次分析都加载整份记录。

在无损压缩测试中，`smallest` 模式将一份 **22 通道、16 位的临床 PSG 压缩至原始采样大小的 30.07%**。全部数字样本均通过逐样本回读校验。

## 从哪里开始

| 目标 | 项目 | 提供的能力 |
| --- | --- | --- |
| 部署团队共享的数据库 | [EEGDB 服务端 · eeg-db](https://github.com/EEG-DB/eeg-db) | HTTP 和 TCP 接口、身份认证、多数据库管理、后台任务 |
| 导入记录、查看波形或在 Notebook 中分析 | [eegdb_client_py](https://github.com/EEG-DB/eegdb_client_py) | 桌面应用、命令行和 Python 接口，支持 EDF、BDF、FIF 等格式 |
| 在应用内直接读写本地数据库 | [eegdb-storage](https://github.com/EEG-DB/eegdb-storage) | 可嵌入的 Go 存储引擎，提供 C、Python 和 .NET 绑定 |
| 在自己的程序中压缩采样或事件 | [eegdb-codec](https://github.com/EEG-DB/eegdb-codec) | Go 编解码接口和只读 C 解码接口，可独立于数据库使用 |

## 四个项目如何协作

```mermaid
flowchart TD
    C["eegdb_client_py · 桌面 / CLI / Notebook"]
    S["eeg-db · 数据库服务"]
    D["eegdb-storage · 本地存储引擎"]
    K["eegdb-codec · 编码与解码"]
    M[("SQLite · 元数据与文件引用")]
    F[(".edb · 压缩数据块与索引")]
    C -->|HTTP / TCP| S
    S -->|Go Store API| D
    C -.->|本地模式 · Python 绑定| D
    D --> K
    D --> M
    D --> F
```

**两种访问方式。** 团队共享数据时，由服务端管理数据库目录和访问权限。单机分析时，安装存储引擎的 Python 绑定后，客户端可以直接打开本地数据库。同一个目录应由一个进程独占。

**写入与压缩。** 存储引擎先把采样写入预写日志（WAL）和内存表（MemTable）。数据落盘时，引擎调用编解码库按块压缩，再将压缩块和索引一起写入 `.edb` 文件。不同数据块可以采用不同的编码方式。

**区间读取。** 引擎先从 SQLite 找到记录对应的文件，再根据通道和采样范围定位块，调用编解码库还原样本。查询还会合并内存表中尚未落盘的数据。

## eegdb-storage 的压缩效率

[nfle1.edf](https://physionet.org/files/capslpdb/1.0.0/nfle1.edf) 是意大利帕尔马 Ospedale Maggiore 医院睡眠障碍中心采集的临床多导睡眠监测（PSG）记录，来自 [PhysioNet CAP Sleep Database v1.0.0](https://physionet.org/content/capslpdb/1.0.0/)。

| 记录时长 | 通道数（其中 EEG） | 原始 16 位采样 | 有效 .edb | 压缩后占比 |
| ---: | ---: | ---: | ---: | ---: |
| 9 小时 4 分 | 22（13） | 534.97 MB | 160.86 MB | **30.07%** |

使用开发中的编码器直接导入完整 EDF，设置固定 120 秒窗口和 `smallest` 模式，并关闭共享 Huffman。导入后重新打开数据库，逐通道核对全部数字样本。

压缩后占比为有效 `.edb` 文件大小除以原始采样字节数。`.edb` 大小包含压缩采样、块头和索引，原始采样大小不含 EDF 文件头。1 MB = 1,000,000 字节。结果仅代表这份记录及上述配置。

### 非睡眠 EEG 的公开 EDF 基准

这组历史基准包含 75 份完整记录。表中占比按各组原始采样总字节数加权计算。

| 数据集 | 记录数 | fast | balanced | smallest |
| --- | ---: | ---: | ---: | ---: |
| EEG Motor Movement/Imagery | 70 | 49.82% | 42.65% | 40.07% |
| CHB-MIT Scalp EEG | 5 | 48.73% | 41.55% | 40.63% |
| 合计 | 75 | 49.21% | 42.03% | 40.39% |

| 模式 | 有效 .edb | 完整数据库目录 | 导入吞吐量 |
| --- | ---: | ---: | ---: |
| fast | 185.30 MB | 197.24 MB | 93.2 MB/s |
| balanced | 158.28 MB | 170.22 MB | 13.0 MB/s |
| smallest | 152.09 MB | 164.03 MB | 12.4 MB/s |

- EEG Motor Movement/Imagery 选取 S001–S005，每人 14 份。 [PhysioNet 数据集](https://physionet.org/content/eegmmidb/1.0.0/)
- CHB-MIT Scalp EEG 选取 chb01_01 至 chb01_05。 [PhysioNet 数据集](https://physionet.org/content/chbmit/1.0.0/)

每份 EDF 单独建库，关闭共享 Huffman，并逐样本回读校验。完整目录包含 SQLite 和日志等开销。导入吞吐量按原始采样总量除以累计导入时间计算。 [逐文件历史数据](edf-import.csv) · [存储版本 fd67e62](https://github.com/EEG-DB/eegdb-storage/tree/fd67e62) · [编码器版本 13dc83a](https://github.com/EEG-DB/eegdb-codec/tree/13dc83a)

## 试用 EEGDB

跟随[服务端快速开始](https://github.com/EEG-DB/eeg-db#快速开始)启动本地服务，生成并上传一份合成 EDF。已有服务端的用户可以直接[安装 Python 客户端](https://github.com/EEG-DB/eegdb_client_py#install-from-source)。只需本地读写时，可从[嵌入式存储示例](https://github.com/EEG-DB/eegdb-storage#快速使用)开始。
