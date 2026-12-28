# Deployment and backup

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/deployment/README.md)

## Single machine

Studio starts new local databases with 60-second storage windows and Balanced compression. Reopening preserves saved settings. Imports follow the destination database policy. Policy changes leave existing EDB segments intact. For embedded applications see [Storage management](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/manage/README.md).

One process owns the directory. Close the application before opening its database directly from a script. Follow the [standalone backup guide](https://github.com/EEG-DB/eegdb-storage/blob/main/docs/en/manage/backup-restore.md), restore into a separate directory and verify a study and its snapshot.

## Team

1. [Deploy Server](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/deploy/README.md). The example listens on loopback. For remote access configure a listener, [certificate names and CA](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/security/tls.md).
2. [Grant access per database](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/security/access.md). Verify a reader can view the study and a writer can import it.
3. [Coordinate database and Catalog backups](https://github.com/EEG-DB/eeg-db/blob/main/docs/en/operations/backup.md) and preserve accounts and configuration separately. Test login, person links and snapshot reads after restoration.

For an existing standalone collection, follow the [handoff guide](../workflows/handoff.md).
