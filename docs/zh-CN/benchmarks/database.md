# 服务端请求计时

[文档目录](../../../README.md#文档目录) · [本章](README.md) · [English](../../en/benchmarks/database.md)

从客户端发出请求到接收并解析完整响应计时。握手和登录单独记录。保持 Study、通道、时间范围、返回类型、缓存条件与并发数一致。记录客户端与服务端硬件、网络延迟、TLS 配置、数据库规模和查询限制。

- 单通道与多通道读窗分别报告耗时、返回样本数、有效字节和传输字节。稀疏通道同时记录请求宽度和实际点数。
- 批量窗口记录每批窗口数与通道数。固定 `snapshot_id` 排除写入变化。并发读写测试另用实时库。
- 统计成功率、每秒请求数和 P50、P95、P99，单列限流、超时和错误。通过请求 ID 关联服务端慢日志。Studio 的绘图和分析单独计时。

[嵌入式测量](README.md)只覆盖本地存储路径。本页给出测量方法，不提供网络吞吐数值。

[TCP](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/tcp-protocol/README.md) · [日志](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/operations/observability.md)
