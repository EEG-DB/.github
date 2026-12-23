# 系统架构 / System architecture

入口由数据归属决定。个人工作区由 Studio 直接打开 Storage 目录。团队数据库由 eeg-db 进程打开，Studio 使用 TCP 访问。不要让两个进程同时打开同一目录。

## 数据路径

1. Studio 的 `studio/io` 解析记录格式并组织通道、样本、来源与事件。远程模式通过 TLS TCP Protobuf，嵌入模式通过 Python 绑定访问原生库。其他应用可以在服务端开启 HTTP 时使用 HTTPS。
2. 服务端验证身份与库权限，解析请求范围并执行预算检查。Storage 通过共享 Catalog 限定各库人员关联，发布状态、任务和数据集位于各库。Study 的采样、事件、质量标记及研究标注保存在各自数据库。
3. Storage 在 SQLite 中记录元数据和段引用，并在数据目录建立进程级锁。采样经 WAL 和 MemTable 刷入 EDB。读取合并内存与相交段并保留缺口。Codec 按通道类型编码块，返回载荷及算法号。
4. Studio 将样本与覆盖区间对齐，按连续段处理滤波、参考、统计、PSD 和 ERP。WebGL 2 绘制波形。原始采样保持独立。外部训练程序可按快照 ID 读窗。

Study 还持久化 `ingest_state` 和 `signal_revision`。上传过程依次经历 `importing`、`ready` 或 `failed`。只有 `ready` Study 可以冻结。标注修订记录创建时的信号修订号，信号追加后旧标注必须重新复核。

## 时间与标记

采样索引按通道解释。信号窗口和研究标注采用相对微秒或相应索引，区间左闭右开，点标注起止相同。采集事件使用采集时钟。Studio 将事件减去录制原点与波形对齐。质量标记、标注集和采集事件各自保存。

```mermaid
flowchart TD
  A[EDF/BDF · FIF · BIDS] --> S[Studio]
  S -->|Local Python / C| E[Storage]
  S -->|TLS TCP 8081| D[eeg-db]
  H[HTTP clients] -->|HTTPS 8080| D
  E --> P[Identity registry and snapshots]
  D --> E
  E --> M[SQLite metadata]
  E --> W[WAL and MemTable]
  W --> B[EDB segments]
  B <--> C[Codec]
```

| 项目 / Project | 主要职责 | Responsibilities |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio) | macOS 阅览、文件交换、标注、频谱、ERP、质检与分组 | Desktop review, file I/O, annotations, spectra, ERPs, quality checks and splits |
| [eeg-db](https://github.com/EEG-DB/eeg-db) | 多库租约、账户权限、协议、预算与审计 | Leases, access control, transports, budgets and audit |
| [eegdb-storage](https://github.com/EEG-DB/eegdb-storage) | 信号、事件、人员、标注、复核、快照和备份 | Signals, events, identities, revisions, reviews, snapshots and backups |
| [eegdb-codec](https://github.com/EEG-DB/eegdb-codec) | 样本与事件编解码、范围读取、C 解码接口 | Sample and event coding, range decoding and a C decoder |

## English

For individual work, Studio owns a local database directory through the Storage binding. For teams, the server owns the directory and Studio connects over TLS TCP. Give each directory a single owner process. Other applications can use optional HTTPS.

Studio parses source formats. The server authorizes reads and writes and enforces budgets. Storage manages identities, publication, tasks and datasets. Storage owns study data, events, quality marks and annotation revisions. It locks each data directory to one owner process. Study import state and signal revision are persisted. SQLite records metadata and file references. WAL and MemTables feed indexed EDB segments. Codec returns encoded bytes and the selected algorithm.

Reads merge memory and relevant segments, preserving gaps. Each channel has its own sample grid. Relative microseconds align annotations and windows. Intervals are half-open and equal annotation endpoints represent points. Subtract the recording origin to align acquisition events. Studio computes montages, filters, statistics, spectra and ERPs and renders through WebGL 2. External training code can consume frozen windows.
