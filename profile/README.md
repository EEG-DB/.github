<div align="center">
<img width="528" src="assets/eegdb-logo.png" alt="EEGDB — From Neurons to Data."></div>

# EEGDB

EEGDB 用于管理 EEG 与 MEG 记录。研究者可以在本机查看波形、保存标注，也可以和团队独立判读同一批记录，再把复核后的信号与标签固定为可重复读取的数据集。

Review EEG and MEG recordings locally or share them with a team. Keep independent annotations, publish consensus and read the same signal windows in subsequent experiments.

[第一次使用 / Get started](https://github.com/EEG-DB/.github/blob/main/docs/getting-started.md) · [文档中心 / Documentation](https://github.com/EEG-DB/.github/blob/main/README.md) · [系统架构 / Architecture](https://github.com/EEG-DB/.github/blob/main/docs/architecture.md)

## 选择入口 / Choose a starting point

| 目标 / Goal | 项目 / Project |
| --- | --- |
| 在 macOS 导入记录、查看波形、分析和标注 / Desktop review | [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio) |
| 为团队提供网络访问、账户、授权和审计 / Shared access | [EEGDB Server](https://github.com/EEG-DB/eeg-db) |
| 在应用中嵌入数据库，读写信号、复核标签并冻结数据集 / Embedded database | [EEGDB Storage](https://github.com/EEG-DB/eegdb-storage) |
| 为已有数据容器编解码样本与事件 / Payload compression | [EEGDB Codec](https://github.com/EEG-DB/eegdb-codec) |

## 从记录到实验 / From recording to experiment

一条记录可以有多份独立标注。同一受试者的多次记录在分组时保持在一起。训练程序根据快照 ID 读取指定通道和时间窗口，按有效区间区分真实的零值与缺失样本。

[团队复核 / Collaborate](https://github.com/EEG-DB/.github/blob/main/docs/collaboration.md) · [准备训练数据 / Prepare training data](https://github.com/EEG-DB/.github/blob/main/docs/ai-integration.md) · [用模拟信号验证流程 / Try simulated data](https://github.com/EEG-DB/.github/blob/main/docs/simulation.md)

各组件的使用和分发条件见对应仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。

See each repository’s license files for use and distribution terms. Visit [eegdb.net](https://eegdb.net) for research collaboration and commercial licensing.
