# 冻结训练数据并读取窗口

[文档目录](../../../README.md#文档目录) · [本章](README.md) · [English](../../en/tutorials/training.md)

离线练习可直接运行 [Storage 合成数据示例](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/zh-CN/tutorials/research-workflow.md)。以下示例通过 Studio 的 TCP 客户端发布无标签快照。

## 准备两条记录

按 [Studio 构建说明](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试)完成构建。在同级 Server 的 `default` 测试库准备两条归属不同人员、信号互不重复的 `ready` 记录。两条记录的通道 0 均应覆盖前 512 点。用实际 ID 替换 `s1`、`s2`，核对 CA 路径并使用有写权限的账户。

将脚本保存为 Studio 根目录的 `freeze_demo.py`。执行会发布 `sleep/v1`，再次发布需使用新版本。只想重读时，使用已保存的快照 ID 和成员清单，跳过冻结。

```python
from getpass import getpass
from studio.io.transport import EEGDBTCPClient
from studio.session import Session

with EEGDBTCPClient("127.0.0.1", 8081, database="default",
                    ca_file="../eeg-db/data/tls/ca.crt",
                    username=input("Username: "), password=getpass()) as client:
    snapshot = Session(client).freeze(
        "sleep", "v1", [{"study_id": "s1"}, {"study_id": "s2"}],
        seed=42, weights=(1, 0, 1),
    )
    print(snapshot.snapshot_id)
    for member in snapshot.members:
        print(member.study_id, member.split)
    sid = snapshot.snapshot_id
    check = client.dataset("CHECK", snapshot_id=sid).check
    if not check.clear:
        raise RuntimeError(str(check))
    windows = [dict(study_id=m.study_id, channels=[0], idx_start=0, idx_end=512)
               for m in snapshot.members]
    result = client.windows(windows, snapshot_id=sid)
    assert len(result.windows) == 2
    print(len(result.windows))
```

```bash
. ./env.sh
"$PY" freeze_demo.py
```

## 核对输出

输出包含快照 ID、两条记录的分组和窗口数 `2`。权重 `(1, 0, 1)` 让两人分别进入训练集与测试集。Studio 默认按 `SHA-256(seed/person_id)` 排序去重后的人员，以最大余数法按 80/10/10 分配。人数少时可能有空集合。成员变化时保留实际划分。

`clear` 为假时先[检查人员变动](../research/README.md)。读取后检查每个通道的实际点数与有效段。监督训练还需在冻结时选定已发布的标签修订。

[冻结接口](https://github.com/EEG-DB/eeg-db/blob/main/docs/zh-CN/research/datasets.md) · [复现实验](reproduce.md)
