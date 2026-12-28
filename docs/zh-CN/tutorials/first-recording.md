# 导入并重开第一条记录

[文档目录](../../../README.md#文档目录) · [本章](README.md) · [English](../../en/tutorials/first-recording.md)

1. 在 macOS 按 [Studio 构建指南](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试)准备同级的 Studio、Storage 和 Codec 仓库，构建后双击 `run.command`。
2. 选择「新建本地数据库」，填写父目录、库名和存储参数。已有库选择「打开本地数据库」，选中库目录本身。
3. 在「数据库」页选取 EDF 或 BDF，核对通道、采样率和时长，确认导入。等待状态变为 `ready`，双击 Study 查看波形。

## 验证写入结果

- 选定一条通道，记下 Study ID、通道 ID、单位和前 30 秒的有效范围。对照源文件检查第一条事件的位置。没有事件时改用已知波形特征。
- 对一个可识别区间保存测试标注，关闭记录并重新打开。检查边界和标签。切换显示滤波后重复检查时间位置。
- 若状态仍为 `importing`，核对源文件和检查点后继续导入。遇到 `failed` 先检查错误及目标库，避免反复新建记录。

[下一步，按 30 秒分期](sleep-staging.md)
