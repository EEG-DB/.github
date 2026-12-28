# 维护组织文档

[文档目录](../../README.md#文档目录) · [English](../en/contributing.md)

组织首页介绍组件，根目录按任务导航，跨组件操作放入对应章节。接口字段和配置以组件手册为准。更新时同步两种语言的路径、示例、预期输出和章节入口。共享图片放在 `docs/assets`，删除过时页面时同步更新引用。

在仓库根目录使用 Python 3.10+ 执行检查。默认检查本仓库和已有同级仓库。完整检查需要同级的 eeg-db、eegdb-codec、eegdb-storage、eegdb-studio 和 eeg-simulator。运行示例需安装 Storage wheel。

```bash
python3 scripts/check_docs.py
python3 scripts/check_docs.py --strict --examples
```

仅自动执行带 `<!-- run -->` 的独立 Python 示例。服务端示例会写入记录或发布快照，请使用测试库。
