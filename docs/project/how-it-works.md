# How It Works

How work flows through this repository, from a research source to the installed environment. This is the canonical description of the workflow; other documents link here instead of repeating it.

Replaces `docs/architecture/repository-workflow.md` and the traceability diagrams of `docs/reviews/traceability-matrix.md` (see [docs/README.md](../README.md), Former Locations).

---

## The Big Picture

```mermaid
flowchart LR
    S["Research source<br/>research/research-sources.md"] --> R["Report<br/>research/reports/"]
    R --> V["Architecture review<br/>docs/reviews/"]
    V --> A["ADR (when needed)<br/>docs/decisions/"]
    V --> F["Resource files<br/>sources/"]
    A --> F
    F --> C["Catalog<br/>sources/CATALOG.md"]
    F --> U["Setup automation<br/>scripts/ (ADR-007)"]
    U --> E["Installed environment<br/>the test machines"]
```

Every adopted resource lists, in its `evidence` field, the report, review or ADR that supports it (ADR-004). How a setup step is born: [docs/setup/README.md](../setup/README.md).

There are three levels of workflow. They do not compete: each one describes a different scope.

## 1. Phase Workflow

Applied to every research phase of [research/research-roadmap.md](../../research/research-roadmap.md). A phase starts only after the previous one is closed.

| Step | Output | Location |
|------|--------|----------|
| Investigation | Evidence-based research following the protocol | [research/research-protocol.md](../../research/research-protocol.md) |
| Research report | `RPT-NNN-<topic>.md`, named as in the roadmap | `research/reports/` |
| Architecture review | Review of the report; selects components | `docs/reviews/` |
| ADR (when needed) | Only when the review produces a permanent decision | `docs/decisions/` |
| Knowledge base update | Resource files derived from the review | `sources/<category>/` |
| Index regeneration | Category indexes and the catalog | `scripts/update_indexes.sh` |
| Validation | Project status checked against the repository | `scripts/validate_status.py` |
| Commit | Feature branch merged into `develop` | Git |

The investigation step is provider-independent: any AI-assisted research that follows the protocol qualifies (it was historically called "Claude Investigation").

## 2. Project Lifecycle

```text
Research → Architecture Review → ADRs → Knowledge Base Update → Setup (tested steps) → Environment Adoption → Continuous Review
```

The first four stages run through the phase workflow. Setup and environment adoption are carried out by this repository's setup automation (ADR-007, T-125) for the AI platforms and components, and by the system setup (outside this project) for the operating system. Continuous review applies to both.

## 3. Resource Lifecycle

```text
Discover → Collect → Classify → Analyze → Compare → Decide → Set up
```

Discover to Decide happen in the research workflow and are recorded in the resource file (ADR-004). Set up happens through the setup automation of this repository (ADR-007); test results are recorded in the resource files, never as a description of a personal machine (ADR-022).

## Project Status

A commit that changes the state of a phase, review, ADR, reconciliation step or open task also updates `docs/status/project-status.json`, the canonical status of the project (AD-4). Rules: [docs/status/README.md](../status/README.md).

## Branches and Versions

- `develop` is the integration branch. Every change is made on a feature branch and merged into `develop` by fast-forward.
- `main` is the stable branch. It only moves by fast-forward from `develop`, when a phase or stage closes; it never receives direct commits or merge commits.
- Every update of `main` is a version `MAJOR.MINOR.PATCH`: a closed phase or stage increases `MINOR`, a correction of an already released state increases `PATCH`. `MAJOR` stays at `0` until the final recommendation (RPT-999) is adopted.
- A version has a section `## [X.Y.Z] - YYYY-MM-DD - <title>` in `CHANGELOG.md`, the `release` section of the status file, and an annotated tag `vX.Y.Z` on `main`. Commit and tag messages follow [AGENTS.md](../../AGENTS.md).
