# 组件概览

[文档目录](../../../README.md#文档目录) · [English](../../en/overview/README.md)

| 组件 | 适合的任务 | 产物 |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md) | 导入记录、阅览波形、分析信号和管理标注 | Study、标注和导出文件 |
| [EEGDB Server](https://github.com/EEG-DB/eeg-db/blob/main/README.md) | 通过 TCP 共享多个库，管理账户、授权与审计 | 受控的网络访问 |
| [EEGDB Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/README.md) | 在应用进程内打开单库，读写信号和冻结数据集 | 数据库目录和快照 |
| [EEGDB Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/README.md) | 为自定义容器编码样本与事件，按范围解码 | 二进制载荷和算法号 |

## 从最小依赖开始

已有文件容器和索引的采集程序可以只集成 Codec。保存载荷后关闭程序，用记录的算法号重新解码一段并核对原数组。若还需要查询跨块时间范围、维护通道标定和标注历史，使用 Storage 管理整个库。

个人阅览可用 Studio 直接打开本地库。多人同时读写时，由 Server 持有目录。数据分析脚本和 Studio 分别建立连接，共用同一条 Study 的标识。

[选择部署方式](../deployment/README.md) · [开发接入](../integration/README.md) · [用模拟器生成输入](../simulation/README.md)
