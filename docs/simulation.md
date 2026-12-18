<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](../benchmarks/README.md)

# EEG Simulator

[**EEG Simulator**](https://github.com/EEG-DB/eeg-simulator) is a physiology-based EEG simulation and visualization application built with MNE-Python and PyQt6.

Instead of generating synthetic waveforms directly at the electrode level, EEG Simulator supports modeling cortical signal sources and projecting their activity onto scalp electrodes through EEG forward models.

It provides a configurable environment for neural signal simulation, algorithm development, neuroscience education, and brain-computer interface research.

## Simulation Architecture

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

## Key Features

| Feature | Description |
| --- | --- |
| Anatomical Modeling | Source spaces, cortical surfaces, BEM models, and EEG forward solutions. |
| Cortical Sources | Define signal sources using dipoles, cortical patches, and anatomical regions. |
| Signal Generation | Oscillations, ERP, Gaussian waveforms, transient signals, and custom waveforms. |
| Source Coupling | Linear, nonlinear, delayed, and geometry-weighted interactions. |
| Electrode Configuration | Configurable electrode montages and output channels. |
| Noise & Artifacts | White, pink, brown, 1/f, power-line, EOG, EMG, and ECG noise. |
| Real-time Visualization | Multi-channel waveforms, FFT spectra, and scalp topographic maps. |
| Data Export | EDF and FIF file export. |
| Live Streaming | Real-time signal streaming through LSL. |
| Project Management | Save and reuse simulation configurations. |

## Anatomical Model & Forward Modeling

Configure anatomical models, cortical source spaces, electrode montages, and EEG forward solutions.

![Model Preparation](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/model.png)

## Cortical Signal Sources

Create configurable cortical signal sources and define their temporal activity, spatial distribution, and interactions.

![Cortical Signal Sources](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/source.png)

## Real-time Visualization

Visualize simulated EEG through multi-channel waveforms, frequency spectra, and scalp topographic maps.

![Real-time Visualization](https://raw.githubusercontent.com/EEG-DB/eeg-simulator/main/docs/pic/realtime.png)

## Research Applications

- EEG signal processing algorithm validation
- Brain-computer interface experiments
- EEG source localization research
- Functional connectivity experiments
- ERP and oscillatory activity simulation
- Noise and artifact removal evaluation
- Synthetic EEG dataset generation
- Neural engineering system validation
- Neuroscience education

[Explore EEG Simulator](https://github.com/EEG-DB/eeg-simulator)
