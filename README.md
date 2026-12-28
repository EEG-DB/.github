# EEGDB

[English](README.en.md) · [快速开始](docs/zh-CN/get-started/README.md) · [文档目录](#文档目录) · [系统架构](docs/zh-CN/architecture/README.md)

**EEGDB 是面向 EEG、MEG 和多通道生理信号的数据库。** 你可以在本机查看一晚的记录，与团队独立判读，再按指定的信号和标注版本读取训练窗口。

## 为什么按记录管理信号

一名受试者连续两晚接受监测。第二晚 C3 在第 10 秒开始漏采一秒，眼电连续。若直接拼接 C3 返回的样本，后面的波形会提前一秒。若把两晚随机分给训练集和测试集，同一个人又会同时出现在两个集合。

EEGDB 用两条 Study 保留各自的时间轴，用人员登记关联两晚。按相同时间范围读取各通道，保留有效区间。发布数据集时按人划分，再选择每晚使用的标注版本。

## 组件与架构

| 组件 | 适合的任务 | 产物 |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md) | 导入记录、阅览波形、分析信号和管理标注 | Study、标注和导出文件 |
| [EEGDB Server](https://github.com/EEG-DB/eeg-db/blob/main/README.md) | 通过 TCP 共享多个库，管理账户、授权与审计 | 受控的网络访问 |
| [EEGDB Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/README.md) | 在应用进程内打开单库，读写信号和冻结数据集 | 数据库目录和快照 |
| [EEGDB Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/README.md) | 为自定义容器编码样本与事件，按范围解码 | 二进制载荷和算法号 |

```mermaid
flowchart TD
  F[EDF / BDF / FIF / BIDS] --> S[Studio]
  S -->|Local binding| L[Storage in Studio]
  S -->|TCP + TLS| B[EEGDB Server]
  H[Other applications] -->|Protobuf over TLS| B
  B --> T[Storage in Server]
  L --> D[Standalone database]
  T --> M[Team databases]
  T --> C[Shared identity Catalog]
  L --> K[Codec]
  T --> K
```

一个数据库目录由一个进程持有。Studio 可以直接使用本地 Storage，也可以作为客户端连接 Server。队员通过 TCP 上的 TLS 连接交换 Protobuf 消息。HTTP 接口默认关闭。

## 快速开始

### 在桌面查看记录

1. 在 macOS 按 [Studio 构建指南](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试)准备同级的 Studio、Storage 和 Codec 仓库，构建后双击 `run.command`。
2. 选择「新建本地数据库」，填写父目录、库名和存储参数。已有库选择「打开本地数据库」，选中库目录本身。
3. 在「数据库」页选取 EDF 或 BDF，核对通道、采样率和时长，确认导入。等待状态变为 `ready`，双击 Study 查看波形。

没有测试文件时，先[生成模拟记录](docs/zh-CN/simulation/README.md)。导入后按[第一条记录](docs/zh-CN/tutorials/first-recording.md)核对事件和标注位置。

### 用 Python 验证缺口

按[安装指南](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/get-started/installation.md)安装适配 Python 3.10+ 的 Storage wheel。示例在临时目录写入两段数据，关闭再打开同一个库。退出时临时库自动删除。

<!-- run -->
```python
from tempfile import TemporaryDirectory
from eegdb_storage import Storage

with TemporaryDirectory() as path:
    with Storage(path) as db:
        db.create_study(dict(study_id="night-1", channels=[
            dict(channel_id=0, label="C3", sample_rate=256, data_type=1)
        ]))
        db.write_int16("night-1", 0, 0, [0] * (10 * 256))
        db.write_int16("night-1", 0, 11 * 256, [12] * (19 * 256))
        db.flush("night-1")

    with Storage(path) as db:
        window, = db.read_windows([dict(
            study_id="night-1", channels=[0], start_us=0, end_us=30_000_000
        )])
        channel, = window["channels"]
        spans = [(s["start"], s["end"]) for s in channel["spans"]]
        assert spans == [(0, 2560), (2816, 7680)]
        assert channel["samples"][0] == 0
        assert channel["sample_count"] == 7424
        print(channel["sample_count"], spans)
```

```text
7424 [(0, 2560), (2816, 7680)]
```

30 秒 × 256 Hz 共 7,680 个位置。前 2,560 个零值有效，第 2,560 至 2,815 号位置缺失。将返回值放回两段区间即可还原时间轴。见[从紧凑样本构造掩码](docs/zh-CN/tutorials/windows.md)。

### 通过 TCP 连接团队数据库

按照 [Server 启动指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/get-started/README.md)构建并启动服务，首次启动按提示创建管理员。在测试库给 `demo` 账户授予写权限。在同一台机器的 `eeg-db` 目录另开终端执行以下命令。

```bash
go run ./examples/tcp/go -user demo -database default
```

示例使用本机 CA 验证 `localhost:8081`，提示输入密码，写入并读回合成记录。每次执行都会在库中保留一条新记录。也可使用 [Python TCP 客户端](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/clients/python.md)。

## 选择部署方式

| 场景 | 目录由谁打开 | 如何控制访问 | 如何恢复 |
| --- | --- | --- | --- |
| 自研分析程序 | 嵌入 Storage 的进程 | 文件权限和应用身份 | 恢复独立库，在临时目录核对已知窗口 |
| 个人阅览 | Studio | 当前系统用户 | 关闭当前库后打开恢复的数据库目录 |
| 团队共享 | Server | 独立账户、按库授权和审计 | 协调恢复数据库与 Catalog，另行恢复账户和服务配置 |

### 在单机上切换工具

在 Studio 新建库时选择父目录和库名，例如父目录为 `~/research`、库名为 `sleep`，实际库目录就是 `~/research/sleep`。从脚本接手时，先让 Studio 释放该目录，然后用 Storage 打开同一路径。脚本结束后关闭实例，再从 Studio 选择「打开本地数据库」。

存储窗口决定数据如何组织到磁盘。研究窗口决定一次查询哪一段信号。即使 Studio 新建库时使用默认的 60 秒存储窗口，也可以读取从第 45 秒到第 75 秒的 30 秒片段。

### 将记录交给团队

保留源文件与本地备份。连接目标服务后重新导入原始记录，核对新旧 Study 的对应关系和人员归属。需要保留的标注可通过 JSON 交接，复核时间位置和信号版本后重新发布。原库中的冻结历史继续由原库管理。

[部署和备份](docs/zh-CN/deployment/README.md) · [本地库交接清单](docs/zh-CN/workflows/handoff.md)

## 数据模型

| 对象 | 示例 | 核对项 |
| --- | --- | --- |
| Study | `night-2` | 同一个人可以有多条记录 |
| 通道 | C3，256 Hz | 编号只在本条记录内有效，0 是合法编号 |
| 事件 | 刺激开始 | 用采集时钟减去记录起点 |
| 质量标记 | 电极接触不良 | 按通道样本位置记录 |
| 研究标注 | 30 秒分期 | 按相对微秒定位，保留集合和修订号 |
| 快照 | `sleep/v1` | 记录唯一的 `snapshot_id` 和成员划分 |

## 信号存储与读取

Storage 在 SQLite 中保存元数据。常规写入经过 WAL 和内存表，刷盘后形成带索引的 EDB 段。Codec 根据数据类型编码信号块。自定义容器需保存实际算法号、样本类型和点数，读取时据此解码。

按通道和时间范围定位数据块。需要精确数字值时读取原始样本，比较幅值前核对标定和单位。多采样率记录按采样率分批请求相同时间段，返回后分别检查覆盖。

[编码格式](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/formats/README.md) · [读取路径](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/internals/read-path.md) · [批量查询](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/query-data/batch-read.md)

## 从判读到训练

1. **导入记录。** 一晚记录保存为一条 Study。核对通道、单位和时间原点，保留采集事件。
2. **检查波形。** 对齐不同采样率的通道，用有效区间区分真实零值和缺失样本。
3. **发布标注。** 两位判读人各自提交结果，复核人裁定分歧并发布带修订号的共识。
4. **划分数据。** 把同一个人的所有记录分到同一集合，检查重复信号，再冻结选定版本。
5. **复现实验。** 用快照 ID 重读相同窗口，配合保存的掩码和预处理参数在外部训练模型。

Studio 的显示滤波和重参考会改变阅览结果。比较两次判读时，同时记录导联和滤波设置。冻结副本保存信号和选定的已发布标签。依赖采集事件或质量记录的研究需单独保存这些输入。

[睡眠分期](docs/zh-CN/tutorials/sleep-staging.md) · [共识复核](docs/zh-CN/workflows/review.md) · [训练前检查](docs/zh-CN/tutorials/training.md)

## 性能测量

[Storage 无损存储测量](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/benchmarks/compression-results.md)覆盖 79 份 EDF 和 4 份 BDF。下表比较相同输入和 10 秒动态窗口上限下的完整 EDB 段大小。压缩倍数按原始数字样本字节数除以 EDB 字节数计算。

| 压缩档位 | EDB 体积 | 压缩倍数 |
| --- | ---: | ---: |
| Fast | 551.940 MB | 1.928× |
| Balanced | 371.992 MB | 2.861× |
| Smallest | 360.080 MB | 2.956× |

规划磁盘容量时还要计入元数据、日志和快照。参阅[性能测量](docs/zh-CN/benchmarks/README.md)了解常规写入、区间查询与编解码的测量方法。

## 文档目录

| 章节 | 内容 |
| --- | --- |
| [快速开始](docs/zh-CN/get-started/README.md) | 选择本地、嵌入式或团队入口 |
| [组件概览](docs/zh-CN/overview/README.md) | 按应用需求选择依赖 |
| [系统架构](docs/zh-CN/architecture/README.md) | 跟踪一次写入和一次读取 |
| [数据模型](docs/zh-CN/concepts/README.md) | 对齐时间、样本和标签 |
| [部署和备份](docs/zh-CN/deployment/README.md) | 配置单库或共享服务，验证恢复 |
| [工作流程](docs/zh-CN/workflows/README.md) | 交接本地记录、组织独立判读 |
| [科研数据管理](docs/zh-CN/research/README.md) | 核验人员、查重和发布版本 |
| [开发接入](docs/zh-CN/integration/README.md) | 选择绑定、协议与读取方式 |
| [教程](docs/zh-CN/tutorials/README.md) | 从第一条记录到可重复的训练输入 |
| [脑电仿真](docs/zh-CN/simulation/README.md) | 生成用于验证的已知信号 |
| [性能测量](docs/zh-CN/benchmarks/README.md) | 比较文件体积与嵌入式读写 |
| [参考资料](docs/zh-CN/resources/README.md) | 查找组件手册和接口参考 |

## 开发与许可

[参与文档维护](docs/zh-CN/contributing.md) · [Storage 开发指南](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/contributing.md) · [Server 开发指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/contributing.md) · [Codec 开发指南](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/contributing.md)

使用和分发条件见各组件仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。
