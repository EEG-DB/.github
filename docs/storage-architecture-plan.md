# 历史方案存档 / Archived research database design

> 本页保留当时的设计、实施和验收记录。了解当前项目请阅读[系统架构](architecture.md)、[Storage 数据模型](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/concepts/data-model.md)和[服务端指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/README.md)。
>
> This archived plan includes historical paths and proposals. Start with the [current architecture](architecture.md).

[中文方案](#zh) · [按文件实施](#changes) · [验收](#acceptance) · [English](#en) · [Implementation guide](#implementation)

<a id="zh"></a>

## 目标与范围

**Storage 独立完成科研数据管理，Server 提供网络化和多用户能力，Studio 完成科研分析与交互。**

一名研究者只安装 Studio 和它所需的 Storage、Codec 组件，就能在本机完成从导入记录到恢复冻结数据集的全过程。 团队通过 eeg-db 访问同一套数据管理能力，服务端负责身份认证、授权、资源控制和审计。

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

### 2. 改造前基线与改动范围

| 入口 | 已有能力或限制 | 规划动作 |
| --- | --- | --- |
| [Storage 公共入口](https://github.com/EEG-DB/eegdb-storage/blob/main/pkg/storage/storage.go) 与 [标注接口](https://github.com/EEG-DB/eegdb-storage/blob/main/pkg/storage/annotations.go) | 可在本地读写信号、事件、质量标记、标注层和版本 | 保留这些实现，以 Store 统一组织科研数据操作，补齐人员、发布、审核、数据集和快照 |
| [服务端 platform](https://github.com/EEG-DB/eeg-db/tree/be678bf28ebeb9eaeec055ae07a975f9b8161d3a/internal/platform) | 人员、发布、任务和快照清单由服务端 SQLite 管理。标注创建与归属登记分两次提交 | 按数据范围分配表和事务。归属、初始版本和发布记录与同库标注共同管理 |
| [数据集冻结](https://github.com/EEG-DB/eeg-db/blob/be678bf28ebeb9eaeec055ae07a975f9b8161d3a/internal/platform/datasets.go) | 冻结依赖 `application.TCPServices`，信号副本位于服务器平台目录 | 从 Store 获取源记录，将归档、清单与引用管理放入 Storage |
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

- **独立库备份**覆盖身份登记及所需密钥、全部科研元数据、有效信号、冻结副本和引用。复用现有文件清单与校验能力，增加跨表、跨文件引用检查。备份介质按包含私人标注和身份材料的数据保护。独立库交接服务端采用重新导入原始记录和重新登记身份的流程。
- **共享部署备份**由 Server 协调暂停相关写入，Storage 在同一一致性边界保存 Catalog 和关联库。账户与服务端配置另行备份。恢复后校验实例 ID、人员映射和快照引用。
- **单库独立恢复**需使用限定在该库的人员映射，避免复制其他库的人员信息和共享密钥。无法确认的映射进入待复核状态。恢复原库保留实例身份，克隆为新库时分配新实例 ID 并显式重建关联。
- 恢复先在隔离目录校验，再交付可打开的数据库。缺失副本、摘要不符或错误的 Catalog 关联应报告确切对象，不能静默发布不完整结果。

<a id="changes"></a>

### 5. 按文件实施

下列路径相对于各自仓库根目录。以一个完整用例为单位交付，每次先实现 Storage 的数据规则和测试，再接入远程与本地调用方。目录和方法名为建议命名。

#### 5.1 eegdb-storage

| 修改位置 | 具体改法 | 验证重点 |
| --- | --- | --- |
| `pkg/storage/storage.go`、`internal/db/db.go`、`internal/meta/schema.go` | 保留独立入口 `Open(path)`。增加可选共享登记入口 `OpenWithCatalog(path, catalog)`。首次建库生成实例 ID，持久化登记模式和共享目录标识，重开时核对 | 目录重命名、同名新库、关联错误的 Catalog、共享目录离线 |
| 新增 `pkg/storage/people.go` 和 `internal/meta/people.go` | 从 Server 的 `internal/platform/people.go` 提取登记、查找、合并、区分、撤销和历史。独立与共享模式共用规则，按实例 ID 限定 Study 关联 | 同一签发方下重复登记幂等，纠错有历史，跨库查找受范围限制 |
| `pkg/storage/annotations.go`、`internal/db/annotations.go`、`internal/meta/annotations.go` | 复用现有层和版本模型，将归属、发布、任务和提交表纳入同库事务。由事务内部函数写入首版和归属，避免先提交再补偿删除 | 注入第二步写入失败，验证首版、归属和任务状态一起回滚 |
| `pkg/storage/windows.go`，复用 `internal/db/coverage.go`、`span_query.go` | 提取现有指纹规范和窗口规划函数。实时数据与快照实现同一个只读接口，统一时间换算、稀疏区间和标定。读取前返回预算所需的样本数 | 同一记录刷盘前后指纹一致，返回顺序、缺口和零值一致 |
| 新增 `pkg/storage/datasets.go`、`internal/db/datasets.go`、`internal/meta/datasets.go` | 从 Server 提取成员检查、信号复制、清单发布和复查。冻结从 Store 获取源数据。单独管理临时副本、已发布引用和活动读者 | 复制中断、发布竞争、同人跨组、复用副本、源记录删除 |
| `internal/db/backup.go`、`check.go`、`db_gc.go`、`internal/meta/deletion.go` | 将备份清单、引用校验和回收扩展到冻结信号及科研元数据。区分删除源记录与显式删除快照 | 备份恢复后可离线读取，损坏副本可定位，仍有引用的信号不被删除 |
| `bindings/native/`、`bindings/c/`、`bindings/python/eegdb_storage/__init__.py`、`bindings/dotnet/Eegdb.Storage/Storage.cs` | 为每组操作补齐原生入口与封装。元数据复用标注绑定的请求模式，采样使用类型化缓冲区。统一错误分类、内存释放和句柄关闭 | 同一测试库顺序交给各绑定读取，比较 64 位索引、通道 0、可选字段和版本号 |

#### 5.2 eeg-db

| 修改位置 | 交给 Storage | 留在 Server |
| --- | --- | --- |
| `cmd/eegdb/serve.go`、`internal/bootstrap/`、`pkg/server/` | 数据库实例 ID、科研表初始化、共享身份登记和归档句柄 | 读取配置、打开和关闭共享目录、管理各库租约、账户与连接 |
| `internal/platform/store.go`、`people.go` | 身份数据和操作规则 | 鉴权、操作人、作用域和审计。库名管理仍由 `pkg/server/catalog.go` 负责 |
| `internal/platform/annotations.go`、`review.go` | 发布、提交和审核状态的一致性 | 在 `internal/application` 统一归属与可见性检查，保留 `assignments.go` 的有效账户及写权限检查 |
| `internal/platform/datasets.go`、`snapshot.go` | 归档与清单、版本校验、快照读取、交叉复查 | 发布授权、请求限额、并发调度、审计和错误映射 |
| `internal/application/duplicates.go`、`windows.go`、`signal_query.go`、`multi_signal_query.go` | 可复用的计算规则和查询执行 | 请求校验、资源预算、超时和取消 |
| `internal/transport/httpapi/`、`internal/transport/tcpapi/protobuf_research.go`、`tcp_server.go` | 通过共享应用服务调用 Store | 路径、消息、会话和响应转换。移除科研接口对 `*sql.DB`、`PlatformDB` 和 `platform.Archive` 的直接引用 |

两种协议调用同一组应用服务。服务端从会话读取操作者和库作用域，不信任请求体自报的身份。将 Storage 错误统一映射为 HTTP 状态与 TCP 错误码。保留现有对外路径、字段号和响应语义。全部调用方切换并完成等价测试后，移除已无职责的 `internal/platform` 实现。

#### 5.3 eegdb-studio 与 eegdb-codec

1. 在 `studio/io/transport/base.py` 定义本地和远程共用的科研操作。在 `storage_client.py` 调用 Python Storage 绑定，在 `tcp_client.py` 调用协议接口。通过 `research.py` 统一返回结构，保留空字段、64 位索引和零值。
2. 在 `studio/session.py` 让 `Session.freeze` 通过共用接口获取人员分组依据，继续使用 `studio/analysis.py` 的 `split_people`，将明确的成员列表发送给所选后端。远程查询保留服务端权限检查。用各自的身份范围确定分组，不要求两个独立登记库产生相同的人员 ID。
3. 在 `studio/app.py` 和 `frontend/main.ts` 接入人员、查重、发布、冻结、快照读取及备份恢复操作。区分实时记录与只读快照，明确显示版本与复查结果。备份恢复对本地目录执行，远程运维通过授权的服务端入口完成。
4. 将 `Makefile` 的本地构建限定为 UI 和原生库，拆分本地测试与 TCP 集成测试。只有远程集成测试构建测试服务器。分别验证无服务端源码构建和有服务端的协议互通。
5. Codec 复用现有载荷和解码接口。通过 Storage 的归档回读测试验证数值与稀疏区间，不向 Codec 引入科研对象或服务端依赖。

#### 5.4 冻结流程与故障验证

| 步骤 | 本地 | 远程 |
| --- | --- | --- |
| 选择成员 | Studio 通过 Python 绑定查询库内人员 | Server 核对身份查询权限并返回允许的数据 |
| 生成分组 | Studio 按人员生成显式 `split` | 同一 Python 算法 |
| 提交 | 本地适配器调用 Storage | TCP 或 HTTP 进入同一授权服务，再调用 Storage |
| 冻结 | Storage 校验、复制、复查、发布 | 同一 Storage 操作，受服务端预算和取消信号约束 |
| 读取 | 根据 `snapshot_id` 只读访问归档 | 服务端核对库与快照权限后读同一归档接口 |

**故障验证。** 在复制结束、清单提交前中断进程。重开后按名称和版本查询，结果必须是完整可读的快照或不存在。若结果不存在，清理未引用的暂存副本后允许重试。若已提交，返回现有版本信息或版本冲突，禁止再次增加引用。任何路径都不能回退到实时 Study 冒充冻结数据。

### 6. 实施顺序与交付条件

<a id="results"></a>

**实施结果**　P0 至 P2 的代码已接入 Storage、Server 和 Studio。元数据版本 8 需新建数据库，不提供旧格式迁移。参见 [Storage 操作](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/tutorials/research-workflow.md) 和 [Studio 测试](https://github.com/EEG-DB/eegdb-studio/blob/main/tests/test_flow.py)。

- 共享冻结在提交前重新核对源数据和人员归属，短期占用登记库写事务。`TestCrashBeforePublication` 在复制后终止子进程，再验证清理与并发重试。
- 单库独立恢复只按本库 Study ID 重建已确认的组，待复核项保持未关联。克隆更换实例 ID。默认无限期保留快照，只有文件持有者能在本地显式删除，网络协议不提供删除入口。
- `backup-all` 固定数据库租约并协调 Catalog 副本，`restore-all` 只恢复到空根目录。账户、TLS、配置和外部冷存储另行处理。独立本地库不能直接改绑到服务端 Catalog。
- 仅包含 Studio、Storage、Codec 源码的临时工作区通过 `make build test-local`。另行通过 TLS TCP、HTTP、桌面、C、Python 和 .NET 测试。未更改依赖锁定版本。

**P0 · 2 至 P2 · 6 的补充验收**

| 阶段 | 验证结果 |
| --- | --- |
| P0 · 2 | 直接保存与带操作人的修订争用同一基线，只有一方成功。已发布共识禁止改名、保存、恢复和删除。拒绝无法作为操作人提交的超长标注人 ID。 |
| P0 · 3 | 复制完成后取消冻结或从另一库合并人员，均不发布清单。释放读者前保留最后一个副本。见 [冻结并发测试](https://github.com/EEG-DB/eegdb-storage/blob/main/internal/db/frozen_test.go)。 |
| P1 · 4 | 读窗核对清单校验和与归档标识。引用表损坏时停止回收。共享库独立恢复前，确认每条活跃记录恰好出现在已确认分组或待复核列表中。 |
| P1 · 5 | C、Python、.NET 顺序打开[同一测试库](https://github.com/EEG-DB/eegdb-storage/blob/main/bindings/python/tests/research_fixture.py)，核对两版标签、通道 0、未填和零置信度、64 位索引、缺口、错误分类和取消检查后的重试。[协议测试](https://github.com/EEG-DB/eeg-db/blob/main/tests/integration/tcpapi/research_test.go)核对同一份已发布共识的 Go、HTTP 和 TLS TCP 结果。 |
| P2 · 6 | Studio 支持候选人复核、区分、合并、撤销及解绑。两种模式按字节比对五种样本类型，并验证解绑改变复查结果后原快照仍然可读。 |

**同机实测 / Local and loopback measurement**

| 模式 / Mode | 写入含刷盘 (samples/s) | 冻结 (ms) | 8 窗中位数 (ms) | 客户端峰值 RSS (MiB) | 归档 (bytes) |
| --- | ---: | ---: | ---: | ---: | ---: |
| 本地 / Embedded | 3,140,734 | 32.90 | 0.772 | 132.91 | 379,218 |
| TLS TCP | 1,655,365 | 30.81 | 2.778 | 113.59 | 379,218 |

[测试脚本](https://github.com/EEG-DB/eegdb-studio/blob/main/tests/bench_research.py) 分进程生成同一单通道 262,144 点 INT16 数据，每次写 16,384 点。每批 8 窗，每窗 1,024 点，预热一批后取 30 批中位数。写入与冻结各测一次，结果受缓存和调度影响。RSS 计入 Python 和本地原生库，TCP 行不含独立服务端进程。

| 阶段 | 牵头项目与工作 | 完成条件 |
| --- | --- | --- |
| P0 · 1 | Storage 定义 Store 接口、实例 ID、独立与共享身份登记、错误类型 | 无服务端依赖即可建库、登记、跨库复核、撤销和重新打开。共享登记不可用时行为明确 |
| P0 · 2 | Storage 实现标注归属、修订、审核和发布事务。Server 统一授权 | 并发修订只有一个成功。模拟提交失败后无孤立归属或半发布共识。越权访问被拒绝 |
| P0 · 3 | Storage 实现指纹、查重、冻结、归档与复查 | 从纯 Go 直接冻结并重读。拒绝同人跨组和重复信号。删除源记录后快照仍可用 |
| P1 · 4 | Storage 统一读窗、备份、恢复、完整性与回收。Server 接入公共 API | 实时与冻结读窗语义一致。通过中断恢复、共享副本及备份往返测试。科研表只由 Storage 读写 |
| P1 · 5 | Storage 提供 C、Python、.NET 绑定。Server 验证 HTTP 与 TCP 行为 | 对同一组样本验证成员、标签、覆盖区间、错误分类、取消和句柄释放 |
| P2 · 6 | Studio 接通本地科研流程，拆分本地构建与远程测试。四个仓库同步文档与基准 | 无 eeg-db 源码和进程即可构建并完成本地验收。远程模式通过权限、盲标、查询预算和协议回归 |

接口契约确定后即可并行准备绑定和测试样本。每组能力先通过 Storage 测试，再切换 Server 和 Studio 的调用。每类科研数据只保留一个权威写入入口。将 API 说明、样例和错误行为随对应实现一起交付。

<a id="acceptance"></a>

### 7. 端到端验收

**本地验收**在没有 eeg-db 源码、二进制、账户和网络服务的环境执行。使用两个受试者的三条不同记录，其中一人有两条记录，另备一份重复文件和一条含缺口与真实零值的通道。

1. 用 Studio 新建本地库，导入 EDF、BDF 和 FIF，核对通道、采样率、单位及事件。登记受试者，确认查重结果。重复文件不参与冻结。
2. 查看波形，运行滤波、频谱、ERP 和质检。创建标注层，依次保存并发布两个版本。确认原始样本和采集事件没有被改写。
3. 故意把同一受试者的两条记录分到不同集合，确认冻结失败。修正分组后冻结两个版本，复用相同信号，分别选择已发布的标注修订。
4. 记录两个版本的清单、指纹和一批跨记录窗口。修改或删除源 Study，关闭并重新打开数据库，确认两个快照仍返回各自的标签、样本和缺口。
5. 备份并恢复到空目录，对比受试者归属、标注历史、清单和窗口结果。删除一个版本并执行回收，验证仍被引用的信号完好。

**服务端验收**使用同一组数据，通过 HTTP、TCP 与本地 API 比较可见结果。增加跨库身份复核、禁用账户、越权访问、盲标隔离、并发冻结、超限查询与中断恢复测试。对照同一环境下的写入吞吐、窗口延迟、冻结耗时、峰值内存和归档体积，分别报告本地与网络结果。

**原方案中的决策项（结果见第 6 节）**包括共享登记的并发协调方式、独立恢复的最小身份映射格式、快照删除权限和保留期限。建议默认显式删除，回收只处理无引用副本。若需保留已有数据库，先确定数据导入与恢复策略，再启用新布局。

<a id="en"></a>

## English

### Follow-up implementation notes

Storage now owns a process-level data-directory lock and restricts newly created database directories and metadata files. Schema version 8 persists Study import status and signal revision bindings. Freeze rejects Studies that are still importing or have failed. Studio exposes blind review task creation, annotation submission, reviewer adjudication and consensus publication. TCP and HTTP person lookup for read-capable accounts returns only the state and a database-scoped pseudonym. Identity mutation and history remain administrator operations.

Independent local libraries use a separate Catalog identity. The supported handoff path is to import the original recordings into the server through Studio, then establish server-side identity assignments. Annotation JSON can be exported and checked before importing. This path does not merge private identity mappings automatically.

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

### 2. Original baseline and implementation scope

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

<a id="implementation"></a>

### 5. Implementation guide by repository

The file tables in [section 5](#changes) give exact repository-relative paths. Deliver one use case at a time, starting with Storage rules and tests, followed by both client paths.

#### 5.1 Storage

- Extend the public Store and metadata schema with persistent instance identity and registry mode. Keep standalone `Open(path)` and add an optional shared `OpenWithCatalog(path, catalog)`. Validate the registry identity when reopening. Test renames, replacement databases, mismatched registries and outages.
- Extract the server's identity operations into a public people API and metadata implementation. Share registration, resolution and history rules across modes. Scope study links by database instance.
- Extend the annotation transaction helpers with ownership, task, submission and publication rows. Inject failure after the initial revision write and verify that ownership, revision and task state roll back together.
- Extract fingerprinting and window planning into Storage. Use a common read interface for live and frozen sources and expose read costs before executing. Compare fingerprints before and after flush and verify gaps, zeros and ordering.
- Implement dataset operations across the public API, database coordinator and metadata transactions. Track staged copies, published references and active readers separately. Extend backup, integrity checks, deletion and collection to cover archived signals.
- Extend native, C, Python and .NET bindings. Reuse structured metadata requests and typed sample buffers. Test errors, release behavior, 64-bit indices, channel zero, optional fields and revision numbers against common fixtures.

#### 5.2 Server

Bootstrap owns configuration, registry lifetime, leases and accounts. Storage owns research schema initialization, database IDs and archive handles. Keep database name management in `pkg/server/catalog.go`.

Server now calls public Storage research APIs. Centralize identity, ownership, visibility, reviewer eligibility and publication authorization in application services. Preserve active account and writer checks in the current assignment services. Keep resource limits, deadlines, cancellation, scheduling and audit in Server.

HTTP and TCP handlers call the same services. Derive actor and scope from the authenticated session. Remove direct research SQL handles and archive objects from transports. Map Storage errors consistently to HTTP and TCP while preserving routes, field numbers and response semantics. Retire redundant platform implementations after parity tests pass.

#### 5.3 Studio and Codec

Define common research operations in the transport interface. Adapt Python Storage bindings and TCP messages to the same result model. Keep optional fields, integer widths and zeros intact.

Route `Session.freeze` through the selected adapter. Keep `split_people` in Python and send explicit assignments. Respect remote identity permissions. Independent registries can assign different person IDs. Connect desktop controls for identity, duplicates, publication, freezing, snapshot reads and recovery. Show the snapshot version and check result separately from live studies. Restore local directories locally and authorize remote maintenance on the server.

Separate UI and native builds from TCP integration targets. Test without a server checkout. Reuse existing Codec payloads and verify lossless archived reads through Storage.

#### 5.4 Freeze and failure test

Both paths resolve authorized people, assign splits in Studio and submit members to Storage. Remote requests first pass through authorization and budget checks. Storage verifies inputs, copies signals, rechecks sources and publishes the manifest. Reads by snapshot ID use the archive exclusively.

Interrupt the process after copying but before manifest commit. Reopening must yield a complete readable version or no version. Reclaim unreferenced staged copies before retrying an absent version. An existing version must return its metadata or a conflict without incrementing references again. Never substitute live data for unavailable frozen data.

### 6. Delivery sequence

**Implementation status**　Storage schema 8 requires a fresh database. Storage locks each data directory, checks the manifest checksum and archive ID before returning frozen samples, persists import state and signal revision, and rejects stale annotation revisions during freeze. A missing reference prevents collection of published data. The C, Python and .NET tests reopen one database after source deletion. A separate test reads one published consensus via Go, HTTP and TLS TCP. Studio supports identity review and blind review in both modes. Studio builds without server sources. See [measurements and decisions](#results) for the single-run write and freeze results, median latency of 30 eight-window reads and peak client RSS. The TCP client measurement excludes the separate server process. Each run used 262,144 INT16 samples. Keep snapshots until explicit local deletion. A local library is handed to a server by re-importing recordings and re-registering identities. Catalog mappings are not merged automatically.

| Stage | Lead and scope | Exit criteria |
| --- | --- | --- |
| P0 · 1 | Storage defines public contracts, instance IDs, registry modes and errors | Create, register, resolve across databases, undo and reopen without server dependencies. Test shared registry outages. |
| P0 · 2 | Storage implements transactional ownership, review and publication. Server centralizes authorization. | A contested base revision yields one winner. Injected failures leave no orphan ownership or partial consensus. Unauthorized reads fail. |
| P0 · 3 | Storage implements fingerprints, duplicate checks, freezing, archives and rechecks | A Go application can freeze and reopen data. Reject duplicate signals and split leakage. Read snapshots after source deletion. |
| P1 · 4 | Storage unifies windows, backups, integrity and collection. Server adopts public APIs. | Live and frozen reads agree. Verify interruption recovery, shared copies and backup round trips. Server issues no direct research-table SQL. |
| P1 · 5 | Storage supplies C, Python and .NET bindings. Server verifies HTTP and TCP behavior. | Compare members, labels, spans, error classes, cancellation and handle release against common fixtures. |
| P2 · 6 | Studio delivers local workflows and separate remote tests. All projects document and measure the result. | Build and run locally without server sources or processes. Pass remote permission, blinding, budget and protocol tests. |

Prepare fixtures and bindings once contracts are defined. Verify each capability in Storage before connecting callers. Maintain one authoritative write path for each record type. Ship API documentation, examples and error behavior with each capability.

### 7. Acceptance scenarios

**Local test.** Use an environment without server sources, executables, accounts or network services. Prepare three distinct studies for two people, two belonging to the same person. Add a duplicate file and a sparse channel containing an actual zero.

1. Create a local database in Studio. Import EDF, BDF and FIF. Check channels, rates, units and events. Register people, confirm the duplicate and exclude it from freezing.
2. Inspect traces, run filters, spectral analysis, ERPs and quality checks. Create a layer and save and publish two successive revisions. Verify that samples and acquisition events remain unchanged.
3. Attempt to place one person in two splits and verify rejection. Correct the split and freeze two versions sharing the same signals with different published labels.
4. Record manifests, fingerprints and cross-study windows. Edit or delete a source study, close and reopen the database. Verify both versions retain the expected labels, samples and gaps.
5. Restore a backup into an empty directory. Compare identity links, revision history, manifests and windows. Delete one version, run collection and verify the remaining signal references.

**Server test.** Compare authorized results using the same data over HTTP, TCP and local calls. Exercise cross-database identity review, disabled accounts, denied operations, blinded visibility, concurrent publishing, query limits and interruption recovery. Measure write throughput, window latency, freeze duration, peak memory and archive size under matching conditions. Report local and network results separately.

**Original decisions, resolved in section 6.** Specify shared registry coordination, the minimum independent restore mapping, snapshot deletion permissions and retention. Prefer explicit deletion and reclaim only unreferenced copies. If existing databases must be retained, establish the import and recovery procedure before enabling a new layout.
