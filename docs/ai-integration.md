# 让两次训练使用相同输入 / Reproducible training data

一次实验至少需要固定三组信息。先用[本地 Python 示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/tutorials/research-workflow.md)练习冻结和读窗，或用下面的 Studio 示例连接团队数据库。

| 记录什么 | 用途 |
| --- | --- |
| 数据库、数据集名称、版本、`snapshot_id` | 找到同一份冻结输入 |
| 成员、按人划分的集合、选定的 `set_id` 和 `revision` | 复查受试者交叉和标签版本 |
| 通道、单位、时间边界、缺失掩码及预处理参数 | 复现实验实际送入模型的数组 |

## 保持同一个人的所有记录在一组 / Split by person

先[核验人员并检查重复记录](collaboration.md)。Studio 的 `Session.freeze` 查询本次成员的归属，按 `SHA-256(seed/person_id)` 排序去重后的人员，用最大余数法分配，默认权重为 80/10/10。人数少时某个集合可能为空，增减成员也可能改变划分。保留最终清单。

远程模式下本库读取权限即可查询受限归属，发布需要写权限，登记变更需要全局管理员。自建客户端要为每条记录提供 `train`、`validation` 或 `test`。Storage 检查分组、导入状态和所选标签版本。快照不包含完整采集事件或质量记录，依赖这些信息时另行固定。

## Studio Python

在 [Studio 本地构建](https://github.com/EEG-DB/eegdb-studio#本地构建和测试)完成后，将示例保存为 Studio 仓库根目录的 `freeze_demo.py`，从该目录执行 `. ./env.sh`，再运行 `"$PY" freeze_demo.py`。服务端需已启动，`default` 库中的两条记录已关联到不同人员且信号有效、互不重复。用实际 Study ID 替换 `s1` 和 `s2`。远端部署需替换主机和端口，必要时向 `EEGDBTCPClient` 提供 `ca_file`。执行会发布一个名为 `sleep`、版本为 `v1` 的快照。示例权重使两个人分别进入训练集与测试集。

Run `. ./env.sh` from the built Studio checkout, then `"$PY" freeze_demo.py` with the script below. Replace `s1` and `s2` with two distinct, nonempty studies in `default` linked to different verified people. This publishes a `sleep` snapshot named `v1`. The example assigns one person each to train and test.

```python
from getpass import getpass
from studio.io.transport import EEGDBTCPClient
from studio.session import Session

with EEGDBTCPClient("localhost", 8081, database="default",
                    username=input("Username: "), password=getpass()) as client:
    snapshot = Session(client).freeze(
        "sleep", "v1", [{"study_id": "s1"}, {"study_id": "s2"}],
        seed=42, weights=(1, 0, 1),
    )
    print(snapshot.snapshot_id)
    for member in snapshot.members:
        print(member.study_id, member.split)
```

## 训练前复查 / Check before training

为 HTTP 示例启用 HTTPS，取得有读取权限的 Bearer 令牌。先调用 `GET /api/v1/databases/{databaseID}/datasets/{snapshotID}/check`。若 `clear` 为假，先核对未解决的人员、跨组交叉或归属变化。以下 JSON 发往 `POST /api/v1/databases/{databaseID}/windows`，换成清单中的真实 ID 和已存在的通道。

```json
{
  "snapshot_id": "snapshot-id",
  "windows": [
    {"study_id":"s1","channels":[0,1],"idx_start":0,"idx_end":512,"physical":true},
    {"study_id":"s2","channels":[0],"start_us":0,"end_us":2000000}
  ]
}
```

每窗选择同采样率的通道，按 `spans` 把紧凑值放回原位置。例如 `[0,2)` 和 `[3,4)` 对应三个值，位置 2 缺失。使用有效掩码，避免跨缺口滤波。只用训练集拟合归一化参数，再应用于验证与测试集。

Train outside EEGDB. Keep one split per person and publish explicit assignments. Recheck the frozen cohort before reuse. Save channels, units, timing, masks and preprocessing settings with the snapshot ID. Preserve any required acquisition events or quality records separately.

[快照内容 / Snapshot](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/research/datasets.md) · [冻结接口 / Freeze](https://github.com/EEG-DB/eeg-db/blob/main/docs/api/datasets.md) · [窗口 / Windows](https://github.com/EEG-DB/eeg-db/blob/main/docs/api/windows.md)
