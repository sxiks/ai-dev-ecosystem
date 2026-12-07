# Documentation Map

Every fact lives in one file; other files link to it. Find what you need by what you want to do.

| I want to... | Read |
|--------------|------|
| Understand the goal and the rules for choosing tools | [project/vision.md](./project/vision.md) |
| See how work flows from research to setup | [project/how-it-works.md](./project/how-it-works.md) |
| See which steps are automated and how | [project/automation-flows.md](./project/automation-flows.md) |
| Learn how the repository and the ecosystem are used day to day | [project/usage-guide.md](./project/usage-guide.md) |
| See how compatibility will be tested (Phase 8) | [setup/compatibility-testing.md](./setup/compatibility-testing.md) |
| Look up a term, a layer or an ID prefix | [project/concepts.md](./project/concepts.md) |
| Know what will be installed and how far the setup is | [setup/README.md](./setup/README.md) |
| See what a machine needs before the setup | [setup/requirements.md](./setup/requirements.md) |
| Browse the adopted tools and their compatibility | [../sources/CATALOG.md](../sources/CATALOG.md) |
| Read a decision and why it was taken | [decisions/](./decisions/README.md) |
| Read the evaluation of a research report | [reviews/](./reviews/README.md) |
| Check the project status | [status/](./status/README.md) and `status/project-status.json` |
| Run or extend a research phase | [../research/](../research/README.md) |
| Contribute a resource or a change | [../CONTRIBUTING.md](../CONTRIBUTING.md) and [../AGENTS.md](../AGENTS.md) |

## Folders

```text
docs/
  project/     Understand: vision, how it works, concepts
  setup/       Set up: setup state, requirements and compatibility tests
  decisions/   Decide: architecture decision records (ADRs)
  reviews/     Evaluate: architecture reviews of the research reports
  status/      Track: canonical project status
```

The other top-level folders are described in the [README](../README.md) (Repository Layout).

## Former Locations

Documents restructured on 2026-12-03. Reports, reviews and ADRs written before that date keep the old names in their text.

| Former file | Now |
|-------------|-----|
| `research/research-context.md` | [project/vision.md](./project/vision.md) |
| `research/research-goals.md` | [project/vision.md](./project/vision.md); its workflow in [project/how-it-works.md](./project/how-it-works.md); its evaluation aspects in `research/research-protocol.md` |
| `research/research-environment.md` | Removed on 2026-12-07 (ADR-022); requirements in [setup/requirements.md](./setup/requirements.md); selection preferences in [project/vision.md](./project/vision.md) |
| `docs/architecture/repository-workflow.md` | [project/how-it-works.md](./project/how-it-works.md) |
| `docs/architecture/glossary.md`, `docs/architecture/taxonomy.md` | [project/concepts.md](./project/concepts.md) |
| `docs/architecture/conventions.md` | [../CONTRIBUTING.md](../CONTRIBUTING.md) (conventions); ID prefixes in [project/concepts.md](./project/concepts.md) |
| `docs/architecture/evaluation-criteria.md` | `research/research-protocol.md` (Evaluation) |
| `docs/reviews/component-registry.md` | [../sources/CATALOG.md](../sources/CATALOG.md) (generated) |
| `docs/reviews/traceability-matrix.md` | [decisions/README.md](./decisions/README.md) (components per ADR); diagrams in [project/how-it-works.md](./project/how-it-works.md) |
| `docs/reviews/ECC-adoption-rationale.md` | `research/archives/ECC-adoption-rationale.md` (superseded by ADR-002) |
| `templates/decisions/decision-template.md` | `templates/decisions/adr-template.md` |
| `templates/comparisons/`, `templates/planning/`, `templates/resources/analysis-template.md` | Removed: never used |
| `sources/plugins/PLG-003` to `PLG-014` | `sources/mods/MOD-001` to `MOD-012` (renumbered on 2026-12-03, table in ADR-013) |
