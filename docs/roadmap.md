<img src="../profile/assets/eegdb-icon.png" width="24" align="absmiddle" alt=""> [EEGDB](../profile/README.md) · [Guides](../README.md) · [Benchmarks](../benchmarks/README.md)

# Research and roadmap

## Proposed integrations

These ideas are open for discussion. They have no scheduled release.

- **AI tools** — Explore a read-only Model Context Protocol (MCP) adapter for dataset discovery, channel metadata and bounded window summaries.
- **Training data** — Build a Python data loader that maps subject partitions and frozen windows to PyTorch batches, with explicit handling of missing samples.
- **Research examples** — Demonstrate a sleep staging experiment from reviewed labels through evaluation on held-out subjects.

[Available HTTP workflow](ai-integration.md)

## Research Directions

EEGDB combines software engineering with research into neurophysiological signal representation, simulation, and data management.

### Neural Signal Storage

- Specialized storage architectures for neurophysiological signals
- High-throughput continuous signal ingestion
- Low-latency random access
- Large-scale neural signal dataset management
- Event-oriented signal retrieval

### Neural Signal Compression

- Lossless neural signal compression
- Adaptive encoding and segmentation
- Multi-channel signal correlation
- Compression-aware random access
- Computationally efficient encoding and decoding

### Neural Signal Simulation

- Physiological EEG simulation
- Cortical source modeling
- Neural source coupling
- Synthetic EEG dataset generation
- Noise and artifact modeling

Research publications, technical reports, and reproducible experimental results will be shared as the project evolves.
