# 训练数据与窗口读取 / Training data and window reads

训练程序在 EEGDB 外部运行。为了让不同实验使用相同输入，先按人员分组，再固定信号与标注版本。每次运行记录快照 ID、模型输入通道、时间范围、缺失值处理和预处理参数。

1. [登记并复核人员](platform.md)，清理重复文件和重复波形。Studio 的 Python 接口 `Session.freeze` 在本地直接查询人员归属，远程 TCP 查询允许读写用户读取数据库范围的匿名化归属结果，身份变更仍需要管理员权限。它对去重后的人员排序，按最大余数法划分，默认权重 80/10/10。
2. 自行构造请求时，每条 Study 指定 `train`、`validation` 或 `test`。同一个人始终在一组。服务端校验显式划分并存储快照。训练集拟合的归一化参数可复用于验证和测试。
3. 清单保存每个成员的 `subject_id`、划分、通道、信号摘要和选定版本的标签。事件和质量标记不随清单冻结。需要这些信息的实验应独立固定输入。
4. 训练前读取 `/datasets/{snapshotID}/check`。身份变更或交叉需复核。向 `POST /api/v1/databases/{databaseID}/windows` 提交下方 JSON，替换示例 ID。一个窗口内通道同频，每批最多 256 窗。
5. 按 `spans` 将紧凑样本放回原始位置，显式生成有效掩码。比如 `[0,2)` 与 `[3,4)` 只有三个值，位置 2 缺失。滤波和分段不得跨越缺口。

## Studio Python

以下示例在 Studio 的 Python 环境中运行。服务端需已启动，`default` 库中的两条记录已关联到不同人员且信号有效、互不重复。用实际 Study ID 替换 `s1` 和 `s2`。执行会发布一个名为 `sleep`、版本为 `v1` 的快照。示例权重使两个人分别进入训练集与测试集。

Run in the Studio Python environment against a running server. Replace `s1` and `s2` with two distinct, nonempty studies in `default` linked to different verified people. This publishes a `sleep` snapshot named `v1`. The example assigns one person each to train and test.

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

## HTTP 窗口请求 / HTTP window request

```json
{
  "snapshot_id": "snapshot-id",
  "windows": [
    {"study_id":"s1","channels":[0,1],"idx_start":0,"idx_end":512,"physical":true},
    {"study_id":"s2","channels":[0],"start_us":0,"end_us":2000000}
  ]
}
```

[冻结 / Freeze](https://github.com/EEG-DB/eeg-db/blob/main/docs/DATASETS.md) · [窗口 / Windows](https://github.com/EEG-DB/eeg-db/blob/main/docs/windows.md)

## English

Train outside EEGDB. Log the snapshot ID, channels, bounds, missing-value policy and preprocessing choices. Resolve people and duplicates before grouping. Studio’s Python `Session.freeze` uses local registration or privileged TCP identity lookups and assigns unique people by largest remainder with default weights 80/10/10.

Submit one explicit split per study, keeping each person in a single group. The server validates and freezes assignments. Fit normalization on training data. Each manifest member includes a scoped pseudonym, split, channels, signal fingerprint and selected published labels. Preserve any required acquisition events or quality records separately.

Check assignments before a run. Replace IDs in the JSON and POST to the windows endpoint. Each of up to 256 windows requires same-rate channels. Scatter packed values by spans and create a validity mask. Spans [0,2) and [3,4) represent three samples and a gap at index 2. Process continuous segments independently.
