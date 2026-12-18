<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](../benchmarks/README.md)

# AI and machine learning with EEGDB

Use the server HTTP API to supply signal windows to an external analysis program or training pipeline. The example below builds a batch of two 30-second windows for a sleep study.

## Select a dataset

With database read access, call `GET /api/v1/databases/{databaseID}/datasets`, then fetch the manifest at `GET /api/v1/databases/{databaseID}/datasets/{snapshotID}`. Choose studies from the intended partition and verify each recording’s channel IDs and sampling rates. See [dataset preparation](platform.md).

## Read a batch

Send this JSON body to `POST /api/v1/databases/{databaseID}/windows` using [server authentication](https://github.com/EEG-DB/eeg-db/blob/main/docs/API.md). Replace the example IDs and channel numbers with values from your database.

```json
{
  "snapshot_id": "snapshot-id",
  "windows": [
    {"study_id": "study-a", "channels": [0, 1], "start_us": 0, "end_us": 30000000, "physical": true},
    {"study_id": "study-b", "channels": [2, 3], "start_us": 60000000, "end_us": 90000000, "physical": true}
  ]
}
```

Time bounds are relative to each recording and exclude the end. The request reads seconds 0–30 of study A and 60–90 of study B. Omitting `snapshot_id` reads live data, which may change between windows.

## Prepare model inputs

- Match results to requests in order. Check channel labels and `data_type` before combining calibrated values.
- Use each channel’s `spans` to locate gaps. Preserve the time axis when masking missing samples. Windows in one batch may have different sampling rates.
- Align [published labels](https://github.com/EEG-DB/eeg-db/blob/main/docs/ANNOTATIONS.md) with the same time intervals using the revisions selected for the snapshot. Save the snapshot ID and preprocessing settings with model results.
- Each request accepts 1–256 windows within server sample budgets. Split oversized batches on HTTP 413. A failed batch returns no waveforms.

## Connecting an AI assistant

An application can expose selected read operations as tools using the [Swagger specification](https://github.com/EEG-DB/eeg-db/blob/main/docs/swagger.json). A practical first tool would accept a snapshot ID and a time range, compute channel statistics locally and return a summary. Restrict access to authorized datasets and review what leaves the research environment.

[Window request and response reference](https://github.com/EEG-DB/eeg-db/blob/main/docs/windows.md) · [Proposed MCP and loader integrations](roadmap.md)
