# EEGDB 文档 / Documentation

当前架构中，Storage 是完整的本地数据仓库，eeg-db 提供网络、账户、权限和审计，Studio 负责导入、阅览、标注、盲标复核和数据集交付，Codec 只负责编码载荷。Study 导入状态、信号修订和标注修订关系由 Storage 持久化。
EEGDB 用于保存、查询和标注 EEG/MEG 记录。研究者可以在本地打开数据库，也可以连接服务端，与团队共享记录、复核标注并冻结可复现的数据集。

EEGDB stores, queries and annotates EEG and MEG recordings. Work locally or connect to a shared server for collaborative review and reproducible datasets.

| 项目 / Project | 主要职责 | Responsibilities |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio) | macOS 阅览、文件交换、标注、频谱、ERP、质检与分组 | Desktop review, file I/O, annotations, spectra, ERPs, quality checks and splits |
| [eeg-db](https://github.com/EEG-DB/eeg-db) | 数据库服务、账户权限、人员登记、盲标、快照和窗口查询 | Database service, access control, identity review, blinded tasks, snapshots and windows |
| [eegdb-storage](https://github.com/EEG-DB/eegdb-storage) | 本地持久化、覆盖区间、事件与标注版本 | Embedded persistence, signal spans, events and revisions |
| [eegdb-codec](https://github.com/EEG-DB/eegdb-codec) | 样本与事件编解码、范围读取、C 解码接口 | Sample and event coding, range decoding and a C decoder |

[系统架构 / Architecture](docs/architecture.md) · [操作指南 / Workflows](docs/roadmap.md) · [科研协作 / Collaboration](docs/platform.md) · [训练数据 / Training data](docs/ai-integration.md) · [性能测量 / Benchmarks](benchmarks/README.md) · [信号仿真 / Simulation](docs/simulation.md)

## 从哪里开始 / Getting started

- 个人阅览或分析请先[构建 Studio](https://github.com/EEG-DB/eegdb-studio)，打开独占的本地库并导入记录。
- 团队共享请先[启动服务端](https://github.com/EEG-DB/eeg-db#快速开始)，在 Studio 连接 TLS TCP 8081。使用 [HTTP API](https://github.com/EEG-DB/eeg-db/blob/main/docs/API.md) 时启用 HTTPS 8080。
- For individual review, build Studio, open a local database exclusively and import a recording.
- For collaboration, start the server and connect Studio on TLS TCP port 8081. Enable HTTPS on port 8080 for HTTP integrations.

各组件的使用和分发条件见对应仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。

See each repository’s license files for use and distribution terms. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
