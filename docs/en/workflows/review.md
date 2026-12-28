# Run an independent review

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/workflows/review.md)

Two readers score the same night. A reviewer publishes a consensus linked to the recording and revision.

## Prepare

- [Grant separate accounts write access](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/security/access.md) to the target database. Verify each login.
- Check rate, duration, import status, coverage and sensitive content in filenames, attributes and labels. A global administrator [registers people](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/people.md) from verified identifiers.
- [Check duplicate sources and signals](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/duplicates.md). Identical signals may carry different annotations. Preserve the readings you need.
- Agree on the vocabulary, overlap rules, time resolution and montage. Check whether existing public labels could bias readers.

## Collect and adjudicate

The reviewer assigns two readers. Each saves a private draft and submits the completed result. Until everyone submits, the reviewer sees only progress within the task. The reviewer then compares disagreements, records the rationale and publishes the full consensus.

| Role | Before handoff |
| --- | --- |
| Reader | Check every interval. Submit an empty array when no targets are present. |
| Reviewer | Save `set_id` and `revision`. Start a new task for corrections. |
| Dataset owner | Check person splits, duplicates and signal revisions. Save `snapshot_id`. |

Blinding limits submission visibility within the task. Public labels, events and quality marks remain visible. Direct access to files or backups may expose drafts. A solo researcher can publish a personal result directly.

[Review rules](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/research/reviews.md) · [Remote operations](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/annotations.md) · [Training data](../tutorials/training.md)
