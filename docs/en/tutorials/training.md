# Freeze training data and read windows

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/tutorials/training.md)

For offline practice run the [Storage example with synthetic data](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/tutorials/research-workflow.md). This example publishes an unlabeled snapshot through Studio’s TCP client.

## Prepare two studies

[Build Studio](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试). In the sibling Server’s `default` test database, prepare two distinct `ready` recordings linked to different people. Channel 0 should cover the first 512 samples in both. Replace `s1` and `s2` with real IDs, verify the CA path and use a writer account.

Save the script as `freeze_demo.py` at the Studio root. It publishes `sleep/v1`. Choose a new version for another publication. For a repeat read, skip freezing and reuse the saved snapshot ID and member list.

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

## Check the result

Expect a snapshot ID, two assignments and a window count of `2`. Weights `(1, 0, 1)` put one person in training and one in testing. Studio sorts unique people by `SHA-256(seed/person_id)` and uses largest remainders with default weights of 80/10/10. Small cohorts may leave splits empty. Preserve the actual assignments as membership changes.

If `clear` is false, [investigate person changes](../research/README.md). Check returned counts and spans for each channel. For supervised training choose published label revisions when freezing.

[Dataset operations](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/datasets.md) · [Repeat an experiment](reproduce.md)
