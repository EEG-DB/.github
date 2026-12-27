# 性能测量 / Performance measurements

选择与实际操作相同的测量范围。

Choose a measurement boundary matching the operation you want to evaluate.

- [78 份公开记录、下载和嵌入式查询 / 78 public recordings, downloads and embedded reads](storage.md)
- [睡眠记录和 75 份公开 EEG 的压缩体积 / Sleep and public EEG compression sizes](compression.md)
- [服务端请求计时 / Timing server requests](database.md)

[Storage 基准 / Storage suite](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/benchmarks/README.md) · [Codec 基准 / Codec suite](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/BENCHMARK.md)

压缩载荷、完整 EDB 段和数据库目录的大小分别计量。整文件吞吐按源文件大小计算，短窗口吞吐按返回的样本计算。服务端还包含连接、授权、编码与传输成本。

Measure payloads, complete EDB files and database directories separately. Full-file rates use source bytes. Range reads use returned sample bytes. Server requests include connection, authorization, serialization and transfer costs.
