# 性能测量

[文档目录](../../../README.md#文档目录) · [English](../../en/benchmarks/README.md)

| 测量 | 分母或计时范围 |
| --- | --- |
| [83 份 EDF/BDF](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/benchmarks/compression-results.md) | 数字样本字节除以完整 EDB 字节 |
| [写入与区间查询](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/benchmarks/README.md) | 用 BenchmarkStorageWriteFlush 测量常规写入，按返回样本字节计算区间查询吞吐 |
| [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/benchmarks/README.md) | 合成数据的载荷与编解码耗时 |
| [服务端请求计时方法](database.md) | 从请求发出到解析完成 |

比较前确认是否计入段头、索引、元数据和归档。不同语料、窗口和计时范围的结果分别报告。
