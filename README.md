# EEGDB organization guide

[Organization homepage](profile/README.md) · [Website](https://eegdb.net)

This repository connects the EEGDB projects. Choose a guide by task.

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
