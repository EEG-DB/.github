# Research

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/research/README.md)

## Establish who owns each recording

Verify issuer and identifier. A matching hint only suggests candidates. A global administrator changes remote registrations. Readers can look up scoped assignments. Check linked studies and record a rationale before merging shared identities across databases.

[Person registration](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/people.md) · [Duplicate sources and signals](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/research/duplicates.md)

## Before publication

- Select distinct studies in one database. Require `ready`, valid signals and verified assignments. Resolve duplicates and cross-split overlaps.
- Specify `train`, `validation` or `test` per study. Keep every study from a person in one split.
- For supervised training, select a published `set_id` and `revision` and verify the signal revision. Omitting labels freezes an empty label array.

## After publication

If publication times out, look up the manifest by name and version before retrying. After identity merges or reassignment, recheck `unresolved`, `overlap` and `assignment_changed`. Record the resolution and publish a new version if needed.

[Snapshot contents](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/research/datasets.md) · [Run a freeze example](../tutorials/training.md)
