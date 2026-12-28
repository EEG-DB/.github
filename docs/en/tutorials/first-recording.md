# Import and reopen your first recording

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/tutorials/first-recording.md)

1. Follow the [Studio build guide](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试) on macOS with Studio, Storage and Codec side by side. Launch `run.command` after building.
2. Create a local database by selecting a parent directory, name and storage settings. To reopen one, select the database directory itself.
3. Select an EDF or BDF file in the database view. Verify channels, rates and duration before confirming import. Wait for `ready` and double-click the study to view waveforms.

## Verify the import

- Record the study ID, channel ID, unit and coverage of the first 30 seconds. Compare the first event to the source or use a recognizable waveform feature if there are no events.
- Save a test annotation on a recognizable interval. Close and reopen the study and check the boundaries and label. Change the display filter and verify the timing again.
- For `importing`, verify the source and checkpoint before resuming. For `failed`, inspect the error and destination before creating another study.

[Next, score 30-second epochs](sleep-staging.md)
