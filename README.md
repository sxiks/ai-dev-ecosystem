# AI Dev Ecosystem

> Research, decide and set up a reproducible AI-assisted development environment on five coding platforms.

This repository investigates the tools of AI-assisted development, keeps the evidence behind every choice, and will install the chosen set on every platform from a clean machine.

```mermaid
flowchart LR
    R["1 · Research<br/>every relevant tool"] --> D["2 · Decide<br/>the smallest complete set"] --> S["3 · Set up<br/>reproducibly, on five platforms"]
```

---

## The Goal: One-Step Setup

```text
clean Linux  →  git clone  →  bootstrap  →  ready-to-use AI workstation
```

**Where it stands:** the setup steps are being documented and are not automated yet. State, rules and next steps: [docs/setup/](./docs/setup/README.md). How the work is split with the operating system setup: [vision](./docs/project/vision.md#desired-end-state).

## What It Covers

Five coding platforms, ten development domains and every layer of AI-assisted development, from agents and skills to MCP servers and free or local models ([scope](./docs/project/vision.md#scope)). The adopted tools, by domain and platform, are in the [catalog](./sources/CATALOG.md); the models chosen for each machine profile, in [docs/setup](./docs/setup/README.md#models-per-machine-profile).

## Start Here

| To... | Go to |
|-------|-------|
| Understand the goal and how tools are chosen | [docs/project/vision.md](./docs/project/vision.md) |
| See how work flows from research to setup | [docs/project/how-it-works.md](./docs/project/how-it-works.md) |
| Learn how to use the repository and the ecosystem | [docs/project/usage-guide.md](./docs/project/usage-guide.md) |
| Follow the setup | [docs/setup/](./docs/setup/README.md) |
| See the research phases | [research/research-roadmap.md](./research/research-roadmap.md) |
| Check the current status and versions | [docs/status/](./docs/status/README.md) and [CHANGELOG.md](./CHANGELOG.md) |
| Find any other document | [docs/README.md](./docs/README.md) |

## Repository Layout

```text
docs/        Vision, setup, decisions (ADRs), reviews and project status
research/    Research protocol, roadmap, sources and reports
sources/     One file per resource, plus the generated catalog
templates/   Templates for resource files and ADRs
scripts/     Indexes, catalog, status validation and the future setup automation
```

## Contributing

Rules for every contributor, human or AI agent: [AGENTS.md](./AGENTS.md) (commits and changes) and [CONTRIBUTING.md](./CONTRIBUTING.md) (resources and conventions).

## License

MIT
