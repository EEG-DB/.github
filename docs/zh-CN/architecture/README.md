# 系统架构

[文档目录](../../../README.md#文档目录) · [English](../../en/architecture/README.md)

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

## 一次导入经过哪些组件

1. Studio 解析文件，预览通道和事件。确认后通过本地绑定或 TCP 写入目标库。远程请求由 Server 验证账户、数据库权限和请求限制。
2. Storage 管理元数据与写入进度。信号通过 WAL 和内存表写入，刷盘时使用 Codec 编码，生成带索引的 EDB 段。
3. 导入完成后检查 `ready` 和实际覆盖。团队部署通过共享 Catalog 关联人员。本地库使用独立登记。

## 读取一段波形

客户端指定 Study、通道和范围。实时查询需要考虑尚未刷盘的数据。冻结查询按快照定位归档信号。Storage 定位相关块并解码，返回样本和覆盖信息。Studio 根据导联与滤波设置绘图。

[Storage 读取路径](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/internals/read-path.md) · [Server 请求处理](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/internals/architecture.md) · [Codec 格式](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/formats/README.md)
