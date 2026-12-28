# 开发接入

[文档目录](../../../README.md#文档目录) · [English](../../en/integration/README.md)

## 在进程中调用

| 入口 | 先验证什么 |
| --- | --- |
| [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/reference/README.md) | 用返回的算法号解码，比较原数组与区间切片 |
| [Storage Go](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/reference/go.md) | 进程内共享实例，刷盘后重开并读回 |
| [Storage Python](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/reference/python.md) | 检查样本类型、有效区间和实际点数 |

C 和 .NET 应用使用 [Storage 原生绑定](https://github.com/EEG-DB/eegdb-storage/blob/main/README.md)。保留库目录的独占访问，按绑定约定释放返回的缓冲区。

## 通过 TCP 接入

1. 用 [Go](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/clients/go.md) 或 [Python](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/clients/python.md) 验证 TLS、登录和数据库选择。自建客户端先核对[握手](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/tcp-protocol/handshake.md)与[帧格式](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/tcp-protocol/framing.md)。
2. 连续波形按[通道范围](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/query-data/channel-query.md)读取。训练任务按[批量窗口](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/query-data/batch-read.md)读取，显式传入快照 ID。
3. 请求失败时保存请求 ID 和[错误码](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/tcp-protocol/errors.md)。写入超时先核对服务器进度再决定是否续传。

已启用 HTTPS 的部署可查阅 [HTTP 参考](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/reference/http-api.md)。
