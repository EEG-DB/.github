# Get started

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/get-started/README.md)

## Start with a recording

1. Follow the [Studio build guide](https://github.com/EEG-DB/eegdb-studio/blob/main/README.md#本地构建和测试) on macOS with Studio, Storage and Codec side by side. Launch `run.command` after building.
2. Create a local database by selecting a parent directory, name and storage settings. To reopen one, select the database directory itself.
3. Select an EDF or BDF file in the database view. Verify channels, rates and duration before confirming import. Wait for `ready` and double-click the study to view waveforms.

[Save and verify a label](../tutorials/first-recording.md). If you have a team account, connect to the server with the host, TCP port, database and credentials. Verify the certificate using the administrator’s instructions.

## Start in code

- For embedded access, [create a temporary study in Go](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/get-started/go.md), reopen the database and compare samples.
- For compression alone, follow the [Codec quick start](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/get-started/README.md) to encode, decode and compare an array sample by sample.

## Verify shared access

Build and start the service with the [Server guide](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/get-started/README.md). Create the initial administrator when prompted and grant `demo` write access to the test database. In a second terminal at the `eeg-db` root on the same host, run the following command.

```bash
go run ./examples/tcp/go -user demo -database default
```

The example verifies `localhost:8081` with the local CA, prompts for a password and writes and reads synthetic data. Each run leaves a new study in the database. A [Python TCP client](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/clients/python.md) is also available.
