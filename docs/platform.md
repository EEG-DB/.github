<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](../benchmarks/README.md)

# Research data platform

A sleep lab may collect several nights per participant and ask two scorers to label each night. EEGDB keeps recording identity, expert decisions and the data used in an experiment distinct.

## Prepare recordings

1. Import recordings using the [server](https://github.com/EEG-DB/eeg-db). Review channel labels, sampling rates and [signal quality](https://github.com/EEG-DB/eeg-db/blob/main/docs/QUALITY.md).
2. [Link studies to verified subjects](https://github.com/EEG-DB/eeg-db/blob/main/docs/PEOPLE.md). Review possible matches before merging identities. Multiple nights from the same participant should share one identity.
3. [Check for duplicates](https://github.com/EEG-DB/eeg-db/blob/main/docs/DUPLICATES.md) using file provenance and signal fingerprints. A matching waveform and a matching subject answer different questions. Review both before splitting the cohort.

## Publish labels

Use [independent annotation revisions or blinded review](https://github.com/EEG-DB/eeg-db/blob/main/docs/ANNOTATIONS.md). For a consensus set, reviewers adjudicate disagreements before publication. Record the published set ID and revision used by each study.

## Freeze an experiment

Create a [dataset version](https://github.com/EEG-DB/eeg-db/blob/main/docs/DATASETS.md) with selected studies, split weights and a seed. The server assigns subjects to partitions and freezes the signals. Include exact published label revisions for supervised learning or omit them for a signal-only dataset.

Database readers can see published versions. Review channel names, labels and custom attributes for identifying information before publication.

Keep the snapshot ID with the experiment. After an identity correction, use the dataset check endpoint to review current subject assignments and possible overlap. Publish a new version if the cohort needs correction.

[Read windows from a snapshot](ai-integration.md) · [Server API](https://github.com/EEG-DB/eeg-db/blob/main/docs/API.md)
