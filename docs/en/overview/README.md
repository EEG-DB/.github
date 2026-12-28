# Components

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/overview/README.md)

| Component | Use it to | Output |
| --- | --- | --- |
| [EEGDB Studio](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md) | Import recordings, view waveforms, analyze signals and manage annotations | Studies, labels and exports |
| [EEGDB Server](https://github.com/EEG-DB/eeg-db/blob/main/README.en.md) | Share databases over TCP and manage accounts, grants and audits | Authenticated network access |
| [EEGDB Storage](https://github.com/EEG-DB/eegdb-storage/blob/main/README.en.md) | Open one database in process, store signals and freeze datasets | Database directory and snapshots |
| [EEGDB Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/README.en.md) | Encode samples and events for a custom container and decode ranges | Binary payloads and algorithm IDs |

## Start with the dependencies you need

An acquisition program with its own container and index can integrate Codec alone. Close the program, reopen the payload and decode a range using the recorded algorithm ID. Compare it against the original array. Use Storage when queries span blocks or the application needs calibration metadata and label history.

For individual review, open a local database in Studio. For concurrent team access, let Server own the directory. Analysis scripts and Studio can use separate connections and refer to the same study ID.

[Choose a deployment](../deployment/README.md) · [Integration](../integration/README.md) · [Generate test inputs](../simulation/README.md)
