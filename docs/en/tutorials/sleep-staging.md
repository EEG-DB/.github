# Align 30-second sleep epochs

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/tutorials/sleep-staging.md)

Counting from the recording origin, epoch 101 begins at 3,000 seconds. Query C3 and EOG separately for the same time interval.

| Channel | Rate | Sample range | Expected count |
| --- | --- | --- | --- |
| C3 | 256 Hz | `[768000, 775680)` | 7,680 |
| EOG | 512 Hz | `[1536000, 1551360)` | 15,360 |

1. Fix the montage, filters, vocabulary and origin. Label bounds in relative microseconds are `[3000000000, 3030000000)`.
2. If C3 returns 7,424 samples, locate gaps using `spans`. Apply the study’s quality or exclusion rule and keep the next epoch at its original start.
3. Save and reopen the labels. Check adjacent epochs for overlaps. For team projects, ask the [reviewer](../workflows/review.md) to publish.

[Storage epoch example](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/tutorials/sleep-epochs.md)
