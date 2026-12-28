# Data model

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/concepts/README.md)

One person may have several studies. A study ID identifies a recording within a database. Channel IDs are local to a study. An account identifies the operator. A person entry links recordings of the participant.

## Align the interval from one to two seconds

| Coordinate | Half-open interval |
| --- | --- |
| Relative microseconds | `[1000000, 2000000)` |
| C3 · 256 Hz | `[256, 512)` |
| EOG · 512 Hz | `[512, 1024)` |

Here both channels start at the recording origin. Subtract that origin from acquisition timestamps before comparison. Quality marks use channel indices and research labels use relative microseconds. A sample on the shared boundary belongs to the later window.

## Signal and label revisions

Track `set_id` and `revision` for annotations. If the signal revision changes, recheck label positions and coverage before choosing a published result. Use a snapshot ID to retrieve the inputs as published.

[Data model](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/concepts/data-model.md) · [Windows and gaps](../tutorials/windows.md)
