# 本地与共享访问 / System architecture

同一套数据模型可以在两个场景使用。个人研究时，Studio 直接打开 Storage。团队协作时，服务端持有数据库，Studio 与其他客户端通过网络访问。两种模式都可以保存标注、复核结果和冻结数据集。

```mermaid
flowchart TD
  F[EDF / BDF / FIF / BIDS] --> S[Studio]
  S -->|Local binding| L[Storage in Studio]
  S -->|TLS TCP| B[EEGDB Server]
  H[Other applications] -->|HTTPS or TLS TCP| B
  B --> T[Storage in Server]
  L --> D[Standalone database]
  T --> M[Team databases]
  T --> C[Shared identity Catalog]
  L --> K[Codec]
  T --> K
```

| 决策 / Decision | 本地 / Local | 团队 / Shared |
| --- | --- | --- |
| 谁持有数据库目录 | 桌面应用或嵌入 Storage 的进程 | 服务端进程 |
| 如何控制访问 | 操作系统文件权限及应用提供的操作人 | 服务端认证、按库授权与审计 |
| 受试者跨记录关联 | 独立登记 | 共享 Catalog，按库实例限定关联 |
| 如何读取信号 | Go、C、Python 或 .NET 绑定 | TLS TCP 或可选的 HTTPS |
| 如何保护数据 | [独立库备份](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/manage/backup-restore.md) | [协调多库备份](https://github.com/EEG-DB/eeg-db/blob/main/docs/operations/backup.md)，另存账户与配置 |

## 从信号到数据集 / Data flow

1. Studio 解析文件并写入通道、采样和事件。应用也可以通过 [Storage API](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/README.md) 写入。远程请求由 [Server](https://github.com/EEG-DB/eeg-db/blob/main/docs/ARCHITECTURE.md) 检查身份、库权限和资源预算。
2. Storage 保存[记录、通道和采集时间](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/concepts/data-model.md)，管理信号的写入、查询和恢复。Codec 处理压缩载荷。读取结果带有实际覆盖区间。
3. Studio 按有效区间显示和分析波形。判读者保存各自的结果集，Storage 保留修订与信号版本的关系。
4. 调用方按人分组，Storage 验证成员和版本并固定信号与标签。训练程序带快照 ID 读取窗口，自行记录预处理参数。

The desktop app or a server owns each database directory exclusively. Storage implements the same recording and research model in both modes. The server supplies account-based access, transport and audit. Studio handles file formats, visualization and analysis. Codec processes payloads.

[开始使用 / Start](getting-started.md) · [历史方案 / Archive](storage-architecture-plan.md) · [文档中心 / Guides](../README.md)
