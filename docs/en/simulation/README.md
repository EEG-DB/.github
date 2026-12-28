# Simulation

[Documentation](../../../README.en.md#documentation) · [简体中文](../../zh-CN/simulation/README.md)

[EEG Simulator](https://github.com/EEG-DB/eeg-simulator/blob/main/README.md) uses MNE-Python and PyQt6 to project coupled cortical sources onto scalp electrodes through a forward model. Set noise, artifacts and duration and inspect waveforms, FFT and topographic views.

1. Start with one source. Save the model, frequency, montage, sampling rate and duration. Change only the source frequency for the second run.
2. Export both runs as EDF or FIF. [Import them](../tutorials/first-recording.md) into separate studies. LSL is a separate simulator output.
3. Verify channel order, coverage and duration. Compare spectral peaks with source frequencies under the same montage and time bounds. If peaks differ from expectations, check sampling rate and display filters.

```mermaid
flowchart TD
    A["Anatomical Model"]
    B["Cortical Signal Sources"]
    C["Source Coupling"]
    D["Forward Model"]
    E["Electrode Montage"]
    F["Noise and Artifacts"]
    G["Simulated EEG"]
    H["Real-time Visualization"]
    I["EDF / FIF / LSL"]

    A --> D
    B --> C
    C --> D
    E --> D
    D --> G
    F --> G
    G --> H
    G --> I

    classDef default fill:#F2ECFA,stroke:#684E91,color:#281D39
    classDef result fill:#FFF0CF,stroke:#B36B00,color:#281D39
    class G,H,I result
```

## Anatomy

![Anatomical model](../../assets/simulation/model.png)

## Cortical sources

![Cortical sources](../../assets/simulation/source.png)

## Live view

![Live waveforms and spectra](../../assets/simulation/realtime.png)
