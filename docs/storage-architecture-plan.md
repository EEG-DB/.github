# EEGDB 独立科研数据库架构规划 / Standalone research database plan

[中文](#zh) · [English](#en) · [现有系统架构 / Current architecture](architecture.md)

<a id="zh"></a>

## 目标与范围

**一名研究者只安装 Studio 和它所需的 Storage、Codec 组件，就能在本机完成从导入记录到恢复冻结数据集的全过程。** 团队通过 eeg-db 访问同一套数据管理能力，服务端负责身份认证、授权、资源控制和审计。

本文是跨项目实施规划。以下接口名和目录名用于说明设计，已发布的接口以各仓库的使用文档为准。

### 1. 目标架构

```mermaid
flowchart TD
    L["Studio · 本地 / Local"] --> B["Python / C bindings"]
    B --> S["Storage · Store"]
    R["Studio · 远程 / Remote"] -->|TLS TCP| D["eeg-db"]
    H["HTTP clients"] -->|HTTPS| D
    D --> A["认证与授权 / Authentication and authorization"]
    A --> S
    G["Go applications"] --> S
    S --> M["单库元数据 / Study and research metadata"]
    S --> F["信号与快照 / Signals and snapshots"]
    S --> I["人员登记 / Identity registry"]
    I --> P["库内登记 / Local registry"]
    I --> C["可选共享登记 / Shared Catalog"]
    F --> K["eegdb-codec"]
```

| 项目 | 负责 | 边界 |
| --- | --- | --- |
| [eegdb-storage](https://github.com/EEG-DB/eegdb-storage) | 科研数据模型、持久化、查询、版本管理、事务、完整性、备份恢复 | 独立运行，不依赖服务端账户、HTTP、TCP 或 Protobuf |
| [eeg-db](https://github.com/EEG-DB/eeg-db) | 多库管理、连接、账户、权限、审计、限流、超时、任务调度、协议转换 | 通过 Storage 公共接口访问科研数据，账户库独立管理 |
| [eegdb-studio](https://github.com/EEG-DB/eegdb-studio) | 文件交换、阅览、标注交互、滤波、重参考、PSD、ERP、质检、受试者分组 | 本地与远程复用 Python 算法，向数据库提交明确的分组与标注 |
| [eegdb-codec](https://github.com/EEG-DB/eegdb-codec) | 样本与事件编解码、范围解码、压缩误差评估 | 处理载荷，不管理 Study、人员、快照或访问权限 |

判断归属时先问三个问题。数据写入后必须始终成立的约束由 Storage 保证。谁能执行操作、谁能看到结果由 Server 决定。研究者可以选择的分析方法和分组策略由 Studio 实现。

### 2. 已核实的实现与改动范围

| 入口 | 已有能力或限制 | 规划动作 |
| --- | --- | --- |
| [Storage 公共入口](https://github.com/EEG-DB/eegdb-storage/blob/main/storage.go) 与 [标注接口](https://github.com/EEG-DB/eegdb-storage/blob/main/annotations.go) | 可在本地读写信号、事件、质量标记、标注层和版本 | 保留这些实现，以 Store 统一组织科研数据操作，补齐人员、发布、审核、数据集和快照 |
| [服务端 platform](https://github.com/EEG-DB/eeg-db/tree/main/internal/platform) | 人员、发布、任务和快照清单由服务端 SQLite 管理。标注创建与归属登记分两次提交 | 按数据范围分配表和事务。归属、初始版本和发布记录与同库标注共同管理 |
| [数据集冻结](https://github.com/EEG-DB/eeg-db/blob/main/internal/platform/datasets.go) | 冻结依赖 `application.TCPServices`，信号副本位于服务器平台目录 | 从 Store 获取源记录，将归档、清单与引用管理放入 Storage |
| [服务端应用层](https://github.com/EEG-DB/eeg-db/tree/main/internal/application) | 查重、查询边界、标定和批量读窗包含可复用的数据规则 | 统一指纹和读窗语义，保留服务端授权、预算和调度 |
| [Studio 会话](https://github.com/EEG-DB/eegdb-studio/blob/main/studio/session.py) 与 [构建入口](https://github.com/EEG-DB/eegdb-studio/blob/main/Makefile) | 本地模式不能冻结数据集，默认构建包含服务端二进制 | 本地绑定支持完整流程，将服务端构建放入远程集成测试目标 |

### 3. 数据库与人员身份

**一个 Store 对应一个可独立管理的科研数据库。** 每个库有持久化的实例 ID，目录名和服务端库名用于定位。重命名保留实例 ID，同名重建分配新 ID。服务端管理库名、目录、租约和并发访问。Storage 管理库内数据及其引用。

| 数据 | 存储位置建议 | 一致性要求 |
| --- | --- | --- |
| Study、通道、采集事件、质量标记、标注、归属、发布、任务、提交和审核决定 | 单库 `meta/meta.db` | 相关行在同一事务中写入 |
| 数据集成员、冻结清单、归档引用、版本和保留状态 | 单库 `meta/meta.db` | 读者只能看到已完整发布的快照 |
| 活跃信号、冻结信号副本 | 单库信号目录及 `snapshots/` | 副本不可变，按有效引用回收 |
| 人员登记、标识摘要、合并与撤销记录 | 独立模式在库内，共享模式在可选 `catalog/catalog.db` | 每个库只使用一个权威身份来源 |
| 登录凭据、会话、数据库权限、TLS 密钥 | 服务端专用目录 | 不进入科研库备份或训练清单 |

**独立模式**使用库内人员登记，打开数据库无需账户服务或额外进程。**共享模式**允许多个库使用同一个人员登记目录。共享登记以库实例 ID 和 Study ID 标识关联，按库限制反查结果。Catalog 只处理跨库身份，不承担服务端库列表、连接管理或单库快照存储。

- 用经核验的签发方与标识登记人员。登记索引保存带密钥摘要，候选线索仅供人工复核。记录合并、区分、解绑和撤销的操作人、理由与时间。
- 共享登记不可用时，依赖身份的写入、冻结和复核返回明确错误。禁止自动切换到空的本地登记。读取已冻结的信号和清单应能独立完成。
- 数据集对外使用受库和数据集范围限制的受试者假名。避免将全局人员 ID、原始身份标识或可跨库关联的线索传给训练程序。

### 4. Storage 公共能力与关键约束

建议通过 `Store` 提供分组接口。下表定义能力范围，具体签名在接口评审时确定。绑定对外使用句柄和类型化结果，避免暴露 SQL 连接、内部引擎对象或服务器请求结构。

| 接口组 | 主要能力 |
| --- | --- |
| `Studies`、`Signals`、`Events`、`Quality` | 记录生命周期、信号读写、标定、覆盖区间、事件和质量标记、文件与信号查重 |
| `People` | 登记、查找、关联、纠错、候选复核与历史 |
| `Annotations`、`Reviews` | 层、工作标签、版本、归属、发布、盲标提交、复核与共识 |
| `Datasets`、`Snapshots` | 校验明确分组、冻结、读取清单、复查人员交叉、批量读窗与引用管理 |
| `Maintenance` | 刷盘、压实、完整性检查、备份、恢复与安全回收 |

#### 4.1 标注、审核和访问控制

Storage 在一次事务内创建标注集、首个版本和归属记录。以 `base_revision` 检查并发修订。发布共识时，结果集、发布记录和任务状态同事务提交。Storage 强制合法状态转换、提交唯一性和已发布版本不可变。

Server 从认证会话确定操作人，核对库权限、参与者资格和结果可见性。HTTP 与 TCP 共用同一授权入口。盲标收集期间，复核人只能查看进度，标注人只能查看自己的提交。本地操作人字段用于记录来源。拥有数据库文件访问权的人可以直接读取数据，本地模式不承诺多人保密隔离。

#### 4.2 查重与查询

Storage 区分文件来源摘要与规范化信号指纹，指纹携带算法版本。缺口、通道顺序、类型和标定按同一规范处理。查重提供依据，人员合并由人工复核决定。

实时库与持久化数据集快照共用读窗接口。按通道解释采样索引，相对微秒边界均向上取整，区间为左闭右开。返回请求顺序、实际覆盖区间、紧凑样本、类型和单位。缺失点与真实零值必须可区分。Storage 提供可预检的读取成本，Server 在读取前应用请求上限、并发和超时策略。重参考、降采样、信号筛选和分析由 Studio 执行。

#### 4.3 数据集冻结与快照

数据集版本限定在单个数据库内。这里的快照是可跨进程重启读取的持久化版本。一次读操作使用的 `QueryStudySignalSnapshot` 仅提供读取期间的一致视图。

1. Studio 按受试者计算分组，为每个成员明确提交 `train`、`validation` 或 `test`。种子和权重仅用于记录分组依据。
2. Storage 检查版本唯一性、成员、人员归属、重复文件与信号以及选定的已发布标注版本。拒绝未解决身份、同人跨组、空记录和无效引用。
3. 记录源数据与人员归属版本。分块复制或复用同库已校验的无损信号副本，保留通道定义、标定和缺口。将新副本持久化并回读验证。
4. 发布前复查源数据和人员归属。共享登记模式必须在身份校验与提交之间防止并发改绑，可采用短期读锁或等效的版本协调机制。大块信号复制期间不持有全局写锁。
5. 一次事务发布清单、成员和归档引用。失败或崩溃后，未发布副本对读者不可见，重启时可识别并清理。重复提交同一版本不能生成两份快照。
6. 原 Study 修改或删除后，快照仍可完整读窗。合并或撤销人员关联只影响复查报告。删除版本时先解除引用，最后一个引用和活动读者释放后才能回收信号副本。

冻结清单至少包含版本、分组、人员假名、指纹版本、信号摘要、通道定义和选定的标签快照。冻结带层标注时保存解释标签所需的层定义和衍生导联输入。默认范围不含完整采集事件和质量记录。依赖事件的 ERP 等实验需单独固定这些输入。完整数据库备份必须包含事件与质量记录。

#### 4.4 备份与恢复

- **独立库备份**覆盖身份登记及所需密钥、全部科研元数据、有效信号、冻结副本和引用。复用现有文件清单与校验能力，增加跨表、跨文件引用检查。备份介质按包含私人标注和身份材料的数据保护。
- **共享部署备份**由 Server 协调暂停相关写入，Storage 在同一一致性边界保存 Catalog 和关联库。账户与服务端配置另行备份。恢复后校验实例 ID、人员映射和快照引用。
- **单库独立恢复**需使用限定在该库的人员映射，避免复制其他库的人员信息和共享密钥。无法确认的映射进入待复核状态。恢复原库保留实例身份，克隆为新库时分配新实例 ID 并显式重建关联。
- 恢复先在隔离目录校验，再交付可打开的数据库。缺失副本、摘要不符或错误的 Catalog 关联应报告确切对象，不能静默发布不完整结果。

### 5. 实施顺序与交付条件

| 阶段 | 牵头项目与工作 | 完成条件 |
| --- | --- | --- |
| P0 · 1 | Storage 定义 Store 接口、实例 ID、独立与共享身份登记、错误类型 | 无服务端依赖即可建库、登记、跨库复核、撤销和重新打开。共享登记不可用时行为明确 |
| P0 · 2 | Storage 实现标注归属、修订、审核和发布事务。Server 统一授权 | 并发修订只有一个成功。模拟提交失败后无孤立归属或半发布共识。越权访问被拒绝 |
| P0 · 3 | Storage 实现指纹、查重、冻结、归档与复查 | 从纯 Go 直接冻结并重读。拒绝同人跨组和重复信号。删除源记录后快照仍可用 |
| P1 · 4 | Storage 统一读窗、备份、恢复、完整性与回收。Server 接入公共 API | 实时与冻结读窗语义一致。通过中断恢复、共享副本及备份往返测试。科研表只由 Storage 读写 |
| P1 · 5 | Storage 提供 C、Python、.NET 绑定。Server 验证 HTTP 与 TCP 行为 | 对同一组样本验证成员、标签、覆盖区间、错误分类、取消和句柄释放 |
| P2 · 6 | Studio 接通本地科研流程，拆分本地构建与远程测试。四个仓库同步文档与基准 | 无 eeg-db 源码和进程即可构建并完成本地验收。远程模式通过权限、盲标、查询预算和协议回归 |

接口契约确定后即可并行准备绑定和测试样本。每组能力先通过 Storage 测试，再切换 Server 和 Studio 的调用。每类科研数据只保留一个权威写入入口。将 API 说明、样例和错误行为随对应实现一起交付。

### 6. 端到端验收

**本地验收**在没有 eeg-db 源码、二进制、账户和网络服务的环境执行。使用两个受试者的三条不同记录，其中一人有两条记录，另备一份重复文件和一条含缺口与真实零值的通道。

1. 用 Studio 新建本地库，导入 EDF、BDF 和 FIF，核对通道、采样率、单位及事件。登记受试者，确认查重结果。重复文件不参与冻结。
2. 查看波形，运行滤波、频谱、ERP 和质检。创建标注层，依次保存并发布两个版本。确认原始样本和采集事件没有被改写。
3. 故意把同一受试者的两条记录分到不同集合，确认冻结失败。修正分组后冻结两个版本，复用相同信号，分别选择已发布的标注修订。
4. 记录两个版本的清单、指纹和一批跨记录窗口。修改或删除源 Study，关闭并重新打开数据库，确认两个快照仍返回各自的标签、样本和缺口。
5. 备份并恢复到空目录，对比受试者归属、标注历史、清单和窗口结果。删除一个版本并执行回收，验证仍被引用的信号完好。

**服务端验收**使用同一组数据，通过 HTTP、TCP 与本地 API 比较可见结果。增加跨库身份复核、禁用账户、越权访问、盲标隔离、并发冻结、超限查询与中断恢复测试。对照同一环境下的写入吞吐、窗口延迟、冻结耗时、峰值内存和归档体积，分别报告本地与网络结果。

**实施前需定稿的细节**包括共享登记的并发协调方式、独立恢复的最小身份映射格式、快照删除权限和保留期限。建议默认显式删除，回收只处理无引用副本。若需保留已有数据库，先确定数据导入与恢复策略，再启用新布局。

<a id="en"></a>

## English

**A researcher with Studio, Storage and Codec should be able to import recordings, freeze datasets and restore them on one machine without running eeg-db.** Teams use the same data operations through a server that authenticates users, enforces permissions, controls resources and audits access.

This is an implementation plan. Interface and directory names illustrate the proposed design. Consult the component guides for available APIs.

### 1. Target architecture

The [architecture diagram](#zh) shows both entry paths. Local Studio uses the Python and C bindings. Remote Studio uses TLS TCP, and HTTP applications use HTTPS. Go applications can embed Storage directly.

| Project | Responsibility |
| --- | --- |
| eegdb-storage | Research data models, persistence, queries, transactions, revisions, integrity, backup and recovery. It runs independently of server accounts and network protocols. |
| eeg-db | Database names and leases, connections, accounts, authorization, audit, limits, timeouts, job scheduling and protocol conversion. Research data is accessed through the public Storage API. |
| eegdb-studio | File exchange, display, editing, filtering, referencing, PSD, ERPs, quality detection and subject assignment. Both modes share the Python algorithms. |
| eegdb-codec | Encoding, range decoding and reconstruction error measurement. The caller manages studies, people, snapshots and permissions. |

Storage enforces conditions that must hold after every write. Server decides who can act and what they can see. Studio implements the researcher's choice of analysis and split strategy.

### 2. Implementation scope

- Extend the existing Store and annotation APIs for people, publication, reviews, datasets and snapshots. Reuse local signals, events, quality marks, layers and revisions.
- Separate server platform tables by data scope. Creating an annotation and registering ownership currently require two commits. Move related study records into one local transaction.
- Dataset freezing currently takes `application.TCPServices` and uses a server archive. Read from Store and let Storage manage copies, manifests and references.
- Move fingerprinting, range resolution, calibration and batch window semantics into Storage. Server applies permissions, budgets and scheduling.
- Studio currently requires a remote session to freeze datasets and builds the server by default. Provide the local binding path and isolate server compilation in remote integration targets.

### 3. Database and identity scope

One Store owns one research database. A persistent instance ID survives renaming. Recreating a database under the same name assigns a fresh ID. Server manages names, directories, leases and concurrent access. Storage manages data and references.

Keep study metadata, events, quality marks, annotation history, ownership, publication, reviews, dataset members, manifests, retention state and archive references in the database's `meta/meta.db`. Store immutable signal copies under the database's own snapshot directory. Credentials, sessions, grants and TLS keys stay outside research backups and training manifests.

Standalone mode uses a local registry. Shared mode uses an optional `catalog/catalog.db` for identities across stores. Each database has one authoritative registry. Bind shared assignments by instance ID and study ID. Scope reverse lookups to the authorized database. Keep database discovery, connection management and snapshot data outside this registry.

Use verified issuer and identifier pairs with keyed digests. Candidate hints support manual review. Record actor, reason and time for identity changes. When a shared registry is unavailable, fail operations that require current identity, including freezing and rechecking. Never create an empty local replacement implicitly. Existing snapshots remain readable. Expose subject pseudonyms scoped to database and dataset in training manifests.

### 4. Public operations and consistency

Group the public API around Store. Bindings expose handles and typed results without SQL connections, internal engine objects or transport messages.

| Proposed groups | Operations |
| --- | --- |
| `Studies`, `Signals`, `Events`, `Quality` | Study lifecycle, typed reads and writes, calibration, coverage, events, marks and duplicate checks |
| `People` | Registration, lookup, linking, correction, adjudication and history |
| `Annotations`, `Reviews` | Rules, working labels, revisions, ownership, publication, blinded submissions and consensus |
| `Datasets`, `Snapshots` | Explicit split validation, freeze, manifests, identity checks, window reads and references |
| `Maintenance` | Flush, compaction, integrity, backup, recovery and reclamation |

#### 4.1 Annotations and review

Create the set, first revision and ownership in one transaction. Check concurrent edits against `base_revision`. Publish consensus, register its revision and change task state atomically. Storage enforces valid transitions, unique submissions and immutable published revisions.

Server derives the actor from the authenticated session and checks grants, eligibility and visibility through a shared authorization path for HTTP and TCP. During blinded collection, reviewers see progress and participants see only their own submissions. Local actor fields record provenance. Direct file access provides no multi-user confidentiality boundary.

#### 4.2 Duplicate checks and reads

Distinguish declared source digests from versioned signal fingerprints. Canonicalize gaps, channel ordering, data types and calibration consistently. A match supplies evidence for review. Identity merges require a separate decision.

Use the same window contract for live and frozen data. Interpret indices per channel, round both relative microsecond bounds up and use half-open ranges. Preserve request order, coverage spans, packed samples, type and unit. Distinguish gaps from actual zero values. Storage exposes cost estimates before reading. Server enforces budgets, concurrency and timeouts. Studio handles referencing, downsampling, selection and analysis.

#### 4.3 Dataset publication

A dataset version belongs to one database. Persistent snapshots survive restarts. The existing `QueryStudySignalSnapshot` provides consistency only for the duration of a read.

1. Studio groups subjects and supplies an explicit train, validation or test assignment per member. Seed and weights record provenance.
2. Storage checks version uniqueness, membership, identities, duplicate files and signals, and exact published label revisions. Reject unresolved identities, split leakage, empty studies and invalid references.
3. Capture source and assignment versions. Copy signals in bounded chunks or reuse verified lossless copies within the database. Preserve calibration, channel definitions and gaps. Persist and verify new copies.
4. Recheck sources and assignments before publication. Coordinate with the shared registry across final validation and commit, for example through a short read lock or equivalent version coordination. Keep bulk copying outside global write locks.
5. Publish the manifest, members and references in one transaction. Incomplete copies stay invisible and can be reclaimed after interruption. Retries cannot duplicate a version.
6. Source edits or deletion leave frozen reads intact. Identity changes affect only recheck reports. After version deletion, reclaim a copy only once its last reference and active reader have been released.

Keep version, split, pseudonym, fingerprint version, signal digest, channel definitions and selected labels in the manifest. Include layer definitions and resolved lead inputs needed to interpret labels. The default freeze excludes complete event and quality records. Event-dependent experiments must preserve those inputs separately. Full database backups include both.

#### 4.4 Backup and recovery

- Standalone backups include registry data and required keys, research metadata, live signals, frozen copies and references. Extend existing file verification with cross-table and cross-file checks. Protect backups as sensitive data.
- For shared deployments, Server coordinates a pause in relevant writes. Storage captures the registry and participating databases at one consistent point. Back up accounts and deployment settings separately. Verify instance IDs, identity mappings and snapshot references after recovery.
- A standalone restore of one participating database needs a scoped identity map that excludes other databases' identities and shared secrets. Flag uncertain assignments for review. Restore the original instance ID for recovery. For a clone, assign a new ID and explicitly rebuild links.
- Validate in a staging directory before opening restored data. Report the exact missing object, digest mismatch or incorrect registry association.

### 5. Delivery sequence

| Stage | Lead and scope | Exit criteria |
| --- | --- | --- |
| P0 · 1 | Storage defines public contracts, instance IDs, registry modes and errors | Create, register, resolve across databases, undo and reopen without server dependencies. Test shared registry outages. |
| P0 · 2 | Storage implements transactional ownership, review and publication. Server centralizes authorization. | A contested base revision yields one winner. Injected failures leave no orphan ownership or partial consensus. Unauthorized reads fail. |
| P0 · 3 | Storage implements fingerprints, duplicate checks, freezing, archives and rechecks | A Go application can freeze and reopen data. Reject duplicate signals and split leakage. Read snapshots after source deletion. |
| P1 · 4 | Storage unifies windows, backups, integrity and collection. Server adopts public APIs. | Live and frozen reads agree. Verify interruption recovery, shared copies and backup round trips. Server issues no direct research-table SQL. |
| P1 · 5 | Storage supplies C, Python and .NET bindings. Server verifies HTTP and TCP behavior. | Compare members, labels, spans, error classes, cancellation and handle release against common fixtures. |
| P2 · 6 | Studio delivers local workflows and separate remote tests. All projects document and measure the result. | Build and run locally without server sources or processes. Pass remote permission, blinding, budget and protocol tests. |

Prepare fixtures and bindings once contracts are defined. Verify each capability in Storage before connecting callers. Maintain one authoritative write path for each record type. Ship API documentation, examples and error behavior with each capability.

### 6. Acceptance scenarios

**Local test.** Use an environment without server sources, executables, accounts or network services. Prepare three distinct studies for two people, two belonging to the same person. Add a duplicate file and a sparse channel containing an actual zero.

1. Create a local database in Studio. Import EDF, BDF and FIF. Check channels, rates, units and events. Register people, confirm the duplicate and exclude it from freezing.
2. Inspect traces, run filters, spectral analysis, ERPs and quality checks. Create a layer and save and publish two successive revisions. Verify that samples and acquisition events remain unchanged.
3. Attempt to place one person in two splits and verify rejection. Correct the split and freeze two versions sharing the same signals with different published labels.
4. Record manifests, fingerprints and cross-study windows. Edit or delete a source study, close and reopen the database. Verify both versions retain the expected labels, samples and gaps.
5. Restore a backup into an empty directory. Compare identity links, revision history, manifests and windows. Delete one version, run collection and verify the remaining signal references.

**Server test.** Compare authorized results using the same data over HTTP, TCP and local calls. Exercise cross-database identity review, disabled accounts, denied operations, blinded visibility, concurrent publishing, query limits and interruption recovery. Measure write throughput, window latency, freeze duration, peak memory and archive size under matching conditions. Report local and network results separately.

**Decisions before implementation.** Specify shared registry coordination, the minimum independent restore mapping, snapshot deletion permissions and retention. Prefer explicit deletion and reclaim only unreferenced copies. If existing databases must be retained, establish the import and recovery procedure before enabling a new layout.
