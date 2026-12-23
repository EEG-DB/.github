# 共享数据库与标注复核 / Shared databases and review

研究团队在同一个数据库中管理记录。每位标注人使用独立账户，管理员按库授予读写权限。Studio 负责查看、编辑与比较结果集，工作流接口负责发布、盲标和复核。

1. **登记与查重**。由全局管理员在上传后使用核验过的编号关联研究对象。相同来源摘要和相同波形分开检查。相同波形可能对应不同的标注。
2. **独立标注**。为每个结果集选择固定层规则，按完整快照保存。写入者编辑自己的草稿。发布后的明确版本供读者查看。质检标记与采集事件独立存放。
3. **盲标**。复核人指定至少两名其他写入者。收集阶段每人仅见自身提交。全员提交后复核人核对差异，提交理由和完整共识，再发布共识版本。任务外的公开内容仍可见。
4. **冻结**。每个成员必须带明确的 `split`。需要标签时指定已发布的 `set_id` 和 `revision`。服务端检查身份、重复信号和跨组冲突。训练前重新检查快照。

本地库文件可直接读出私人草稿。Storage 会锁定正在使用的数据目录，备份和目录访问仍需独立控制。独立本地库不能直接挂接到服务端 Catalog。交接时在 Studio 连接服务端并重新导入原始记录，再登记服务端人员归属。标注可导出 JSON 后按 Study ID 导入并复核时间范围。

[人员 / People](https://github.com/EEG-DB/eeg-db/blob/main/docs/PEOPLE.md) · [查重 / Duplicates](https://github.com/EEG-DB/eeg-db/blob/main/docs/DUPLICATES.md) · [标注 / Annotations](https://github.com/EEG-DB/eeg-db/blob/main/docs/ANNOTATIONS.md) · [训练数据 / Training data](ai-integration.md)

## English

Use separate accounts and grant access per database. Edit and compare sets in Studio. Use the workflow APIs for publication and blinded review.

1. A global administrator links uploaded studies to verified identities. Compare source digests and signal fingerprints independently. Identical signals may have different labels.
2. Save complete revisions under fixed layer rules. Writers control private drafts. Published revisions are available to readers. Quality marks and acquisition events are separate.
3. A reviewer assigns at least two other writers. Participants see their own submissions during collection. After all submit, the reviewer compares results, records a reason and publishes consensus. Public material outside the task remains visible.
4. Freeze members with explicit splits and optional exact published set revisions. The server checks identity, duplication and cross-split conflicts. Recheck the snapshot before training.

Direct access to local files can reveal private drafts. Protect directories and backups. An independent local library uses its own Catalog identity. Import the original recordings into the server through Studio before registering server-side identities. Export annotation JSON only after checking the target Study and signal revision. Preserve accounts, configuration and TLS separately.
