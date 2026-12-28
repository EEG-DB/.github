# Integration

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/integration/README.md)

## In-process calls

| Entry point | First check |
| --- | --- |
| [Codec](https://github.com/EEG-DB/eegdb-codec/blob/main/docs/en/reference/README.md) | Decode using the returned algorithm ID and compare slices |
| [Storage Go](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/reference/go.md) | Share the instance, flush, reopen and verify samples |
| [Storage Python](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/reference/python.md) | Check sample type, spans and count |

C and .NET applications use [native Storage bindings](https://github.com/EEG-DB/eegdb-storage/blob/main/README.en.md). Maintain exclusive directory ownership and follow binding rules for releasing returned buffers.

## TCP access

1. Verify TLS, login and database selection in [Go](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/clients/go.md) or [Python](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/clients/python.md). For a custom client consult the [handshake](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/tcp-protocol/handshake.md) and [framing](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/tcp-protocol/framing.md).
2. Use [channel ranges](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/query-data/channel-query.md) for continuous traces and [batch reads](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/query-data/batch-read.md) with an explicit snapshot ID for training.
3. Save request IDs and [error codes](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/tcp-protocol/errors.md) on failure. Check server progress after a write timeout before resuming.

For deployments with HTTPS enabled, see the [HTTP reference](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/reference/http-api.md).
