# Automation Flows

Design of the four automation flows of this project (T-122, ADR-014), approved on 2026-12-03 (RPT-005, Iteration 2). This file is the canonical description; the research behind it is in `research/reports/RPT-005-engineering-utilities.md`, section I2.5.

---

## Rules for Every Flow

- Nothing commits, merges, pushes, tags or publishes on its own. Every result arrives as a proposal or a patch that the maintainer approves ([AGENTS.md](../../AGENTS.md)).
- Links are cleaned of tracking and token parameters (`fbclid`, `mcp_token` and similar) before anything is stored.
- Credentials stay in environment variables and never reach the repository (ADR-011).
- Code from sources is cloned outside the repository and is never run during intake.

## Flows

| Flow | Trigger | Automated | Maintainer | Implementation | State |
|------|---------|-----------|------------|----------------|-------|
| Source intake | The maintainer sends links | Clean links; find duplicates in `research/research-sources.md` and the catalog; shallow clone outside the repository; record license, last commit, size, install route, bundled scripts, network calls and platform support; draft the intake register rows | Choose what enters the research | `scripts/intake_check.py`; the agent runs it and drafts the rows | Implemented (Phase 5 closure, 2026-12-03) |
| Phase research | A phase of the roadmap starts | Fact sheets with the intake script; draft report and review; after approval, resource files from the approved selection, indexes, catalog, status validation, link check and a patch with its checksum | Approve the selection; apply the patch | `scripts/new_resource.py`, `scripts/check_links.py`, `scripts/update_indexes.sh`, `scripts/validate_status.py` | Implemented (Phase 5 closure, 2026-12-03) |
| Agent-based development | Work on a project | Superpowers workflow (WKF-001); domain agents and skills; OpenSpec when the project keeps living specifications (MET-004); Council Review for decisions with stakes (SKL-052); the checks of each domain before review (ADR-015); SkillSpector before installing a skill (UTL-006); secret guards (MOD-001, MOD-013) | Approve plans, commits and merges | Project instruction template (`AGENTS.md` and its platform equivalents) and platform configuration installed by the setup | Designed; implemented in Phase 8 (ADR-014) |
| Models update | Every 30 days, run by the maintainer | List model files (`sources/models/`) whose Last review is older than 30 days; re-check limits, catalogs and data policies with the intake script and the providers' pages; draft the updates | Approve the updates | `scripts/intake_check.py` and the model files of ADR-006 | Designed (ADR-006); a stale-file check is added in Phase 8 |

## Phase Workflow

The steps these flows automate are described in [how-it-works.md](./how-it-works.md).
