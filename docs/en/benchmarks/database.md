# Timing server requests

[Documentation](../../../README.en.md#documentation) · [Chapter](README.md) · [简体中文](../../zh-CN/benchmarks/database.md)

Measure from client dispatch through response parsing. Report handshake and authentication separately. Hold the study, channels, bounds, output type, cache and concurrency constant. Record both machines, network latency, TLS settings, database size and query budgets.

Track latency, returned samples, useful bytes and wire bytes for single and multiple channels. For sparse reads, log requested width and returned count. In batch tests record windows and channels per request. Pin a snapshot for repeatable reads and use a live database for concurrent writes.

Report success rate, requests per second and P50/P95/P99 with throttling, timeouts and errors listed separately. Correlate request IDs with slow logs. Time rendering and analysis separately. Embedded results cover local storage only. This page specifies a measurement method without claiming network throughput.

[TCP](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/tcp-protocol/README.md) · [Logs](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/operations/observability.md)
