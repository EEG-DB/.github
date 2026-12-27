# 打开第一条记录 / Your first recording

准备一份可以用于测试的 EDF 或 BDF 文件。没有现成记录时，可从[仿真示例](simulation.md)生成。选择工作方式后，先完成一次导入、读回和标注。

## 在 Mac 上查看 / Local review

1. 按 [Studio 构建指南](https://github.com/EEG-DB/eegdb-studio#本地构建和测试)准备 Studio、Storage 和 Codec。启动 Studio，选择「打开本地数据库」，指定新的空目录。
2. 在「数据库」页选择文件。先核对通道、采样率、记录时长、事件和拟写入的标识，再选择「确认导入」。一条记录对应一个 Study。
3. 双击 Study 打开波形。记下一条通道和时间范围，保存一份标注，再次打开记录并核对位置。显示滤波和导联设置由 Studio 处理，采样值独立保存。

## 从团队数据库开始 / Shared review

由管理员[启动服务端](https://github.com/EEG-DB/eeg-db#快速开始)并[分配账户权限](https://github.com/EEG-DB/eeg-db/blob/main/docs/operations/access.md)。在 Studio 选择「连接服务器」，填写地址、TCP 端口、数据库名和账户。默认端口为 8081，默认库名为 `default`。远端连接核对公开 CA 和证书名称。连接成功后沿用上面的导入与核对步骤。

同一个数据库目录只交给一个进程持有。服务端持有的目录由客户端通过网络访问。

<a id="handoff"></a>

## 把本地工作交给团队 / Handoff

独立库和共享 Catalog 的身份范围不同。保留本地库及原始文件，在 Studio 连接目标服务端后重新导入原始记录。建立本地 Study 与新 Study 的对应表，重新核验人员归属。需要交接的标注先从本地导出 JSON，再导入对应记录。复查时间原点、导联、信号修订和标签后重新发布。该流程不会自动合并人员登记或复制冻结历史。

## 无需桌面应用 / Programmatic use

从 [Storage 的 Go 示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/get-started/go.md)创建临时数据库，或[用 Python 冻结两条合成记录](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/tutorials/research-workflow.md)。已有服务器时可以直接执行 [HTTPS 写入与查询](https://github.com/EEG-DB/eeg-db/blob/main/docs/API.md)。

Build Studio on macOS and open a private directory, or connect to a server with an individual account. Preview channels and identifiers before import, then reopen the study and check a saved label. To hand a standalone collection to a team, reimport sources, register people again and verify imported annotation JSON against the new studies.

[团队协作 / Collaboration](collaboration.md) · [文档中心 / Guides](../README.md)
