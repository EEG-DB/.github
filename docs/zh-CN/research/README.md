# 科研数据管理

[文档目录](../../../README.md#文档目录) · [English](../../en/research/README.md)

## 先确定哪些记录属于同一个人

核对签发方和编号。相同匹配线索只用于提示候选人。远程登记变更由全局管理员执行，普通读取账户可查询库内受限归属。共享登记的合并可能影响其他库，先核对关联记录并记录理由。

[人员登记](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/research/people.md) · [重复来源与信号](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/research/duplicates.md)

## 发布前检查

- 选择同一库中互不重复的 Study。状态应为 `ready`，具有有效信号和明确归属。先解决重复或跨组记录。
- 每条记录明确指定 `train`、`validation` 或 `test`。同一个人的所有记录进入同一集合。
- 监督训练选择已发布的 `set_id` 和 `revision`，核对信号修订。省略标签时冻结空标签数组。

## 发布后复查

若发布超时，先按名称与版本查询清单，确认是否成功。人员合并或归属调整后重新检查 `unresolved`、`overlap` 和 `assignment_changed`。记录处理结果，必要时发布新版本。

[快照保存范围](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/research/datasets.md) · [运行冻结示例](../tutorials/training.md)
