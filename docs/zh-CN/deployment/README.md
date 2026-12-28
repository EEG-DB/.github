# 部署和备份

[文档目录](../../../README.md#文档目录) · [English](../../en/deployment/README.md)

## 单机

新建本地库时，Studio 默认使用 60 秒存储窗口和 Balanced。打开已有库时保留保存的策略。导入沿用目标库配置。更改策略不会重写已有 EDB 段。程序直接嵌入时按 [Storage 配置](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/manage/README.md)设置。

一个进程独占目录。要从脚本直接打开 Studio 的本地库，先关闭占用它的应用。按[单库备份指南](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/manage/backup-restore.md)备份到独立位置，在新目录恢复并抽查一条记录及其快照。

## 团队

1. 按[部署指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/deploy/README.md)启动 Server。示例只监听回环地址。远端部署配置监听地址和[证书名称与 CA](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/security/tls.md)。
2. 为每位成员[按库授权](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/security/access.md)。用只读账户验证可以查看目标记录，再用写账户执行导入。
3. [协调备份各库与 Catalog](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/operations/backup.md)，另存账户和配置。恢复演练要同时核对登录、人员归属与快照读取。

已有独立库时按[本地库交接](../workflows/handoff.md)迁入记录。
