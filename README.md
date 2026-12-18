# <img src="profile/assets/eegdb-icon.png" width="44" align="absmiddle" alt=""> EEGDB organization guide

**From Neurons to Data.**

[Organization homepage](profile/README.md) · [Website](https://eegdb.net)

Follow a signal from [cortical simulation](docs/simulation.md) through [storage and retrieval](docs/architecture.md) to a [training batch](docs/ai-integration.md), or choose a guide below.

| Task | Guide |
| --- | --- |
| Organize recordings and publish reviewed labels | [Research data platform](docs/platform.md) |
| Read reproducible training examples | [AI and machine learning](docs/ai-integration.md) |
| Choose the server, embedded storage or standalone codec | [Architecture](docs/architecture.md) |
| Download public recordings and compare results | [Benchmarks](benchmarks/README.md) |
| Explore synthetic EEG generation | [Simulation](docs/simulation.md) |
| Follow proposed integrations and research | [Roadmap](docs/roadmap.md) |

## Maintaining the guides

Keep the organization homepage in `profile/README.md`. Link to component repositories for API contracts, installation steps, benchmark scripts and license terms. When updating a performance figure, include the workload, units, dataset and measurement date in the corresponding benchmark guide. Keep proposed interfaces in the roadmap until they ship.

## Visual identity

Use the [full logo](profile/assets/eegdb-logo.png) with its “From Neurons to Data.” tagline on the organization homepage. Use the [icon](profile/assets/eegdb-icon.png) at 24 px beside the navigation on guide pages. Keep both images at their original aspect ratios.

Use purple (`#684E91`) for the signal and processing steps. Use amber (`#FFB83D`) for outputs, arrows and highlights on dark plum (`#281D39`). Label chart series directly so readers can compare values without relying on color.
