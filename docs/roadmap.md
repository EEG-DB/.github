# 按任务选择入口 / Choosing a workflow

### 本地阅览

在 [Studio](https://github.com/EEG-DB/eegdb-studio) 打开独立目录，导入文件后双击 Study。用通道组、导联和显示滤波查看波形。查看当前窗口的频段功率和 ERP，或将质检结果保存为标注集。

### 团队复核

[启动服务端](https://github.com/EEG-DB/eeg-db)，使用全局管理员创建账户并授予库权限。在 Studio 中连接 TLS TCP。通过[协作流程](platform.md)发布个人版本或共识。保留独立账号与各自的提交。

### 嵌入与科研计算

程序内存储使用 [Storage](https://github.com/EEG-DB/eegdb-storage)，已有容器只需压缩块时使用 [Codec](https://github.com/EEG-DB/eegdb-codec)。需要固定训练输入时按[训练数据指南](ai-integration.md)读取快照。验证采集场景可用[模拟器](simulation.md)生成文件。

### 本地库交接到服务器

在 Studio 连接目标服务端并重新导入原始记录，然后登记服务端人员归属。独立 Storage 库和服务端共享 Catalog 使用不同的身份范围。交接标注时导出 JSON，导入匹配的 Study 后核对时间范围和信号修订。该流程不会自动合并 Catalog 身份映射。

[架构 / Architecture](architecture.md) · [测量方法 / Measurement](../benchmarks/README.md)

## English

For local review, import a recording into an exclusive Studio directory. Open the study, adjust channels and montage, inspect band power and ERPs or save a quality report as a label set.

For team review, start the server, create accounts and grant database permissions. Connect Studio via TLS TCP and publish individual or consensus revisions through the collaboration APIs.

Embed Storage for database operations or Codec for payloads in your own container. Read snapshots for fixed training inputs. Generate test files with EEG Simulator.

To hand a local library to a server, connect Studio to the server and re-import the original recordings. Register identities in the server Catalog. Export annotations as JSON, import them into the matching Studies and check their time ranges and signal revisions. Catalog identity mappings are not merged automatically.
