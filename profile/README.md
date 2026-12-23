<div align="center">
<img width="528" src="assets/eegdb-logo.png" alt="EEGDB — From Neurons to Data.">
</div>

EEGDB 用于保存、查询和标注 EEG/MEG 记录。研究者可以在本地打开数据库，也可以连接服务端，与团队共享记录、复核标注并冻结可复现的数据集。

EEGDB stores, queries and annotates EEG and MEG recordings. Work locally or connect to a shared server for collaborative review and reproducible datasets.

Storage is the complete local repository. `eeg-db` adds network access, accounts, permissions and audit. Studio handles import, review, annotation, blind review and dataset preparation. Codec remains a payload encoding library.
[Studio](https://github.com/EEG-DB/eegdb-studio) · [启动服务端 / Start the server](https://github.com/EEG-DB/eeg-db#快速开始) · [文档中心 / Documentation](https://github.com/EEG-DB/.github/blob/main/README.md)

| 项目 / Project | 主要职责 | Responsibilities |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio) | macOS 阅览、文件交换、标注、频谱、ERP、质检与分组 | Desktop review, file I/O, annotations, spectra, ERPs, quality checks and splits |
| [eeg-db](https://github.com/EEG-DB/eeg-db) | 数据库服务、账户权限、人员登记、盲标、快照和窗口查询 | Database service, access control, identity review, blinded tasks, snapshots and windows |
| [eegdb-storage](https://github.com/EEG-DB/eegdb-storage) | 本地持久化、覆盖区间、事件与标注版本 | Embedded persistence, signal spans, events and revisions |
| [eegdb-codec](https://github.com/EEG-DB/eegdb-codec) | 样本与事件编解码、范围读取、C 解码接口 | Sample and event coding, range decoding and a C decoder |

## 从记录到研究数据集 / From recording to dataset

在 Studio 导入文件，按通道和时间查看信号，选择导联与滤波器，保存独立标注。多人研究可在服务端登记受试者、发布共识并冻结明确划分的数据集。训练代码按快照 ID 读取窗口，结合实际覆盖区间处理缺失值。

Import a recording in Studio, inspect channels and time ranges, choose a montage and filters and save labels independently. Teams can register people, publish consensus and freeze explicit splits. Training code reads windows by snapshot ID and uses coverage spans to locate gaps.

[系统架构 / Architecture](https://github.com/EEG-DB/.github/blob/main/docs/architecture.md) · [操作指南 / Workflows](https://github.com/EEG-DB/.github/blob/main/docs/roadmap.md) · [科研协作 / Collaboration](https://github.com/EEG-DB/.github/blob/main/docs/platform.md) · [训练数据 / Training data](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md) · [性能测量 / Benchmarks](https://github.com/EEG-DB/.github/blob/main/benchmarks/README.md) · [信号仿真 / Simulation](https://github.com/EEG-DB/.github/blob/main/docs/simulation.md)

## 嵌入式存储性能 / Embedded storage performance

<img width="100%" src="assets/highlights.svg" alt="Fast 260.88 MB/s import, 411.29 MB/s read. Smallest 3.01×.">

78 份公开 EDF 文件，10 秒存储窗口，启用系统缓存。文件基准在本地直接生成 SSTable 并读取全部通道，读回后逐点核对。压缩倍数按源文件和完整 EDB 的字节数计算。

Direct SSTable imports and local full reads cover 78 public EDF files with ten-second windows and OS caching enabled. Samples were verified outside the read timer. Ratios compare source file bytes with complete EDB bytes.

| Compression profile | Import (MB/s) | All-channel query (MB/s) | EDB size (MB) | Compression ratio |
| --- | ---: | ---: | ---: | ---: |
| Fast | 260.88 | 411.29 | 513.92 | 1.97× |
| Balanced | 75.97 | 202.14 | 349.24 | 2.90× |
| Smallest | 33.99 | 114.20 | 336.88 | 3.01× |

[复现步骤与数据来源 / Reproduction and data](https://github.com/EEG-DB/.github/blob/main/benchmarks/storage.md)

## 信号仿真 / Signal simulation

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator) 可通过皮层源和正向模型生成用于验证工作流的 EEG。将 EDF 或 FIF 输出导入 Studio 即可查看。

EEG Simulator projects cortical activity to sensors through a forward model. Import its EDF or FIF output in Studio to exercise the workflow.

![EEG Simulator](assets/realtime.png)

各组件的使用和分发条件见对应仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。

See each repository’s license files for use and distribution terms. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
