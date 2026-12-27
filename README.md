# EEGDB 文档 / Documentation

EEGDB 将一次 EEG 或 MEG 记录保存为一条 Study。可以从任意通道读出指定时段，单独保存采集事件和研究标注，再把一组记录及选定的标签版本冻结为数据集。

An EEGDB study holds one recording. Read time ranges, preserve gaps, keep labels separate from acquisition events and freeze versioned datasets for repeatable analysis.

## 选择起点 / Start with a task

| 目标 / Goal | 从这里开始 / Start here | 完成标志 / Check |
| --- | --- | --- |
| 查看第一条记录 / View a recording | [Studio 入门](docs/getting-started.md) | 能重新打开 Study 并查看同一段波形 |
| 在程序里使用 EEGDB / Embed | [Go 写入示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/get-started/go.md) 或 [Python 科研示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/tutorials/research-workflow.md) | 关闭重开后读回样本，或按快照读窗 |
| 建立团队数据库 / Share | [启动服务](https://github.com/EEG-DB/eeg-db#快速开始) → [按库授权](https://github.com/EEG-DB/eeg-db/blob/main/docs/operations/access.md) | 成员能使用独立账户访问指定库 |
| 发布复核结果 / Review | [协作与共识](docs/collaboration.md) | 得到已发布的标注集 ID 与修订号 |
| 准备训练输入 / Train | [分组、冻结和读取窗口](docs/ai-integration.md) | 能用相同快照 ID 重复读取输入 |

## 按组件查阅 / References

- [系统架构](docs/architecture.md)说明本地与共享两条访问路径。[本地库交接](docs/getting-started.md#handoff)说明如何迁移研究工作。
- [Studio](https://github.com/EEG-DB/eegdb-studio) 负责文件交换、阅览、分析、标注交互和人员分组。[模拟记录](docs/simulation.md)可用于练习导入。
- [Server](https://github.com/EEG-DB/eeg-db/blob/main/docs/README.md) 提供网络、多库、账户、权限、请求限制和审计。接入时选择 [TCP](https://github.com/EEG-DB/eeg-db/blob/main/docs/TCP_PROTOBUF_V1.md) 或 [HTTP](https://github.com/EEG-DB/eeg-db/blob/main/docs/API.md)。
- [Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/README.md) 提供嵌入式数据库，管理信号、事件、标注、人员归属、复核、快照和备份。
- [Codec](https://github.com/EEG-DB/eegdb-codec) 提供样本与事件的编码、解码和载荷格式。

[已有基准资料 / Benchmarks](benchmarks/README.md)

各组件的使用和分发条件见对应仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。

See each repository’s license files for use and distribution terms. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
