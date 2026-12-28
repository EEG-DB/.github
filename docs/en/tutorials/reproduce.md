# Compare inputs across two runs

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/tutorials/reproduce.md)

Save this checklist alongside the training code. After moving machines, replay one known window before starting the full experiment.

| Order | Compare | If different |
| --- | --- | --- |
| 1 | Database, name, version, `snapshot_id` | Check for live reads |
| 2 | Members, splits, `set_id` and `revision` | Check identity changes and label selection |
| 3 | Channel order, units, bounds, counts and masks | Verify calibration, origin and gaps |
| 4 | Event and quality versions, filters and normalization | Compare separately saved inputs and code versions |

Fit normalization on training data alone and apply the same parameters to validation and test sets. Snapshots retain signals and selected labels. Manage full events, quality records, original files and identity registrations separately.
