![EEGDB — From Neurons to Data.](https://raw.githubusercontent.com/EEG-DB/.github/main/profile/assets/banner.svg)

[English](https://github.com/EEG-DB/.github/blob/main/profile/README.md) · [快速开始](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/get-started/README.md) · [文档目录](https://github.com/EEG-DB/.github/blob/main/README.md#文档目录) · [系统架构](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/architecture/README.md)

# EEGDB

**EEGDB 是面向脑电（EEG）、脑磁（MEG）和多通道生理信号的数据库。** 它将原始信号、采集事件和研究标注按记录组织起来，支持按通道和时间范围读取波形。

研究者可以在本机导入和分析记录，也可以连接团队数据库，独立判读并发布共识标注。开展实验时，可以将选定的信号和标注版本冻结为数据集，供后续分析和模型训练重复使用。

## 选择组件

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

## 从记录到实验

1. **导入记录。** 一晚记录保存为一条 Study。核对通道、单位和时间原点，保留采集事件。
2. **检查波形。** 对齐不同采样率的通道，用有效区间区分真实零值和缺失样本。
3. **发布标注。** 两位判读人各自提交结果，复核人裁定分歧并发布带修订号的共识。
4. **划分数据。** 把同一个人的所有记录分到同一集合，检查重复信号，再冻结选定版本。
5. **复现实验。** 用快照 ID 重读相同窗口，配合保存的掩码和预处理参数在外部训练模型。

[第一条记录](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/tutorials/first-recording.md) · [睡眠分期](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/tutorials/sleep-staging.md) · [团队判读](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/workflows/review.md) · [准备训练数据](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/tutorials/training.md)

## 在项目中使用

- **采集工具**可以单独使用 [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/get-started/README.md) 保存信号块，或嵌入 [Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/get-started/README.md) 管理多条记录。
- **研究团队**可以通过 [Go 和 Python 客户端](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/clients/README.md) 从同一服务读取批量窗口。
- **教学和测试**可用 [EEG Simulator](https://github.com/EEG-DB/.github/blob/main/docs/zh-CN/simulation/README.md) 生成已知参数的记录，核对文件导入与频谱。

## 无损存储测量

[Storage 无损存储测量](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/benchmarks/compression-results.md)覆盖 79 份 EDF 和 4 份 BDF。下表比较相同输入和 10 秒动态窗口上限下的完整 EDB 段大小。压缩倍数按原始数字样本字节数除以 EDB 字节数计算。

| 压缩档位 | EDB 体积 | 压缩倍数 |
| --- | ---: | ---: |
| Fast | 551.940 MB | 1.928× |
| Balanced | 371.992 MB | 2.861× |
| Smallest | 360.080 MB | 2.956× |

## 合作与许可

使用和分发条件见各组件仓库的许可文件。研究合作与商业授权请访问 [eegdb.net](https://eegdb.net)。
