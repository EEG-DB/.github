# 快速开始

[文档目录](../../../README.md#文档目录) · [English](../../en/get-started/README.md)

## 有一份记录

1. 在 macOS 按 [Studio 构建指南](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试)准备同级的 Studio、Storage 和 Codec 仓库，构建后双击 `run.command`。
2. 选择「新建本地数据库」，填写父目录、库名和存储参数。已有库选择「打开本地数据库」，选中库目录本身。
3. 在「数据库」页选取 EDF 或 BDF，核对通道、采样率和时长，确认导入。等待状态变为 `ready`，双击 Study 查看波形。

按[第一条记录](../tutorials/first-recording.md)保存并复查一份标注。已有团队账户时直接选择「连接服务器」，填入主机、TCP 端口、库名和账户，按管理员提供的信息校验证书。

## 在代码中使用

- 本机直接读写可先用 [Go](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/get-started/go.md) 在临时目录创建一条记录，关闭重开后核对样本。
- 只需压缩时，按 [Codec 入门](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/zh-CN/get-started/README.md)对同一数组做编码、解码和逐点比较。

## 验证共享访问

按照 [Server 启动指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/get-started/README.md)构建并启动服务，首次启动按提示创建管理员。在测试库给 `demo` 账户授予写权限。在同一台机器的 `eeg-db` 目录另开终端执行以下命令。

```bash
go run ./examples/tcp/go -user demo -database default
```

示例使用本机 CA 验证 `localhost:8081`，提示输入密码，写入并读回合成记录。每次执行都会在库中保留一条新记录。也可使用 [Python TCP 客户端](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/clients/python.md)。
