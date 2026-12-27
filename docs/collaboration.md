# 组织一次独立判读 / Collaborative review

以两位标注人和一位复核人对同一晚记录做睡眠分期为例。希望得到的交付物是一份已发布的共识标注，能明确追溯到某条记录和某个修订。

## 开始前 / Prepare

- 管理员给三位成员分配独立账户和目标库的写权限。按[授权指南](https://github.com/EEG-DB/eeg-db/blob/main/docs/operations/access.md)确认各自能登录。
- 核对采样率、记录时长、导入状态和真实覆盖。检查文件名、属性和通道标签中的敏感内容。由全局管理员用经核验的编号[登记人员](https://github.com/EEG-DB/eeg-db/blob/main/docs/api/people.md)。
- [检查重复来源与重复信号](https://github.com/EEG-DB/eeg-db/blob/main/docs/api/duplicates.md)。相同的波形可以有不同的标注，保留需要的判读结果。
- 约定标签词表、时间粒度、重叠规则和导联版本。若需要独立判读，先确认库中已有的公开标注是否会影响判断。

## 收集和复核 / Review

复核人创建任务并指定两位标注人。两人分别保存自己的草稿，确认完整后提交。全员提交前，复核人只能查看进度。全员提交后复核人对照差异，记录裁定理由和完整标签，最后发布共识。

| 角色 | 交付前检查 |
| --- | --- |
| 标注人 | 已按共同规则检查全部区间。没有目标时提交空数组 |
| 复核人 | 已明确处理分歧。记录共识的 `set_id` 与 `revision`，纠错另建任务 |
| 数据集负责人 | 核对人员分组、重复信号和标注对应的信号版本，记录最终 `snapshot_id` |

盲标限制本任务内的提交可见性。已有的公开结果、事件与质量标记仍然可见。直接访问本地文件和备份可能读到私人草稿。单人研究可以直接发布个人结果，跳过多人任务。

Give each participant a separate account. Agree on labels and timing, inspect pre-existing public information and collect independent submissions. The reviewer publishes a reasoned consensus after all participants submit. Record the set ID and revision for the dataset owner.

[复核规则 / Review rules](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/research/reviews.md) · [远程接口 / Requests](https://github.com/EEG-DB/eeg-db/blob/main/docs/api/annotations.md) · [准备训练数据 / Training](ai-integration.md)
