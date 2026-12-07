# Research Roadmap

This document defines the order in which the complete ecosystem will be investigated.

---

Version: v2.11
Last Updated: 2026-12-07

Nine phases: seven approved on 2026-11-13 (architectural reconciliation, AD-1), Phase 8 added on 2026-12-03 (ADR-014) and Phase 9 added on 2026-12-07 (ADR-018). Version v1.0 had five phases and a final phase: Phase 4 was Plugins only (`RPT-004-plugins.md`) and Phase 5 was Utilities only (`RPT-005-utilities.md`).

Each phase follows the phase workflow ([docs/project/how-it-works.md](../docs/project/how-it-works.md)). A phase starts only after the previous one is closed (`research-protocol.md` · Incremental Research Mode).

---

## Phase 1

Ecosystems

Sources

- GStack
- Superpowers
- ECC

Output

RPT-001-ecosystems.md

---

## Phase 2

Agents

Sources

- agency-agents
- multica
- ruflo
- trifecta perfecta (guide; moved to the Guides section of `research-sources.md` in Iteration 2)
- all-deploy
- the-architect
- cyber-neo

Iteration 2 (2026-12, T-120)

- wshobson/agents
- VoltAgent/awesome-claude-code-subagents
- 0xfurai/claude-code-subagents
- davepoon/claude-code-subagents-collection
- darrenhinde/OpenAgentsControl

Iteration 3 (2026-12, development domains, ADR-009)

- Domain agents in the collections above
- New domain sources listed in the Source Intake Register of `research-sources.md`

Output

RPT-002-agents.md (Iterations 1 to 3)

---

## Phase 3

Skills

Sources

- karpathy-skills
- caveman
- prompt-master
- skills.sh
- Official and domain skill sources listed in the Phase 3 intake register of `research-sources.md` (2026-12-02)

Output

RPT-003-skills.md

---

## Phase 4

Plugins, MCP Servers and Mods

Sources

- claude-mem
- claude-plugins-official
- MCP Servers listed in `research-sources.md` · MCP Servers
- Mods: Claude Code mods, Claude desktop app mods and community equivalents, including OpenCode interface plugins (added on 2026-12-02)

Output

RPT-004-plugins-mcps-mods.md

---

## Phase 5

Engineering Utilities, Methodologies, LSPs and Workflows

Sources

- spec-kit
- OpenSpec
- MarkItDown
- Scrapling
- gsd-core
- ai-engineering-hub
- Claude Code Security Review
- LSPs and workflows referenced by the sources above
- ECC rules (source of UTL-005), recorded in Iteration 1

Parts (ADR-014): (1) methodologies, (2) utilities, (3) language servers per domain, (4) workflow resources and the design of the automation flows of T-122 (source intake, phase research, agent-based development; the models update flow waits for T-121), (5) the utilities and methodologies layer of every domain. Iteration 1 covers parts 1 and 2; Iteration 2 covers parts 3 to 5.

OpenCode 2 has no language server runtime (ADR-012): for OpenCode, LSP research records the lint, type check and test commands that replace diagnostics in each domain.

Output

RPT-005-engineering-utilities.md

---

## Phase 6

Additional References

Sources

- Documentation, OpenAI and Additional References sections of `research-sources.md`, except skills.sh, which is covered in Phase 3

Output

RPT-006-additional-references.md

---

## Phase 7

Final Consolidation

Eight iterations (decided on 2026-12-03, extended on 2026-12-04 and 2026-12-06): Iteration 1, models (T-121, `RPT-007-models.md`); Iteration 2, alternative coding agents and development environments (T-124, `RPT-008-alternative-platforms.md`); Iteration 3, documentation tools (maintainer request of 2026-12-04, `RPT-009-documentation-tools.md`). Added on 2026-12-06 at the maintainer's request before approving RPT-999: Iteration 4, new sources (`RPT-010-new-sources.md`); Iteration 5, ecosystem audit (`RPT-011-ecosystem-audit.md`); Iteration 6, operational architecture and usage guide (`RPT-012-operational-architecture.md`, `docs/project/usage-guide.md`); Iteration 7, coverage closure and usage model (`RPT-013-coverage-closure.md`, `docs/setup/compatibility-testing.md`); Iteration 8, the consolidation below (formerly Iteration 4). Phase numbers do not change. In the consolidation, overlapping components are marked with when to use each; nothing is removed.

Review every previous report.

Compare all recommendations.

Remove redundant tools.

Generate the definitive ecosystem, with compatibility for each target platform (ADR-005).

Output

RPT-999-final-recommendation.md

---

## Phase 8

Setup and Migration

Starts after Phase 7 (ADR-014). The final set of adopted components is installed and tested on the test machines, and the tested steps are automated (ADR-007).

First step, done on 2026-12-07 before setup begins (maintainer decision): subagent research, `research/reports/RPT-014-subagents.md` (review `docs/reviews/RPT-014-architecture-review.md`; ADR-019, ADR-020, ADR-021).

Tasks

- T-127 — Migration of the test machines to OpenCode 2 (ADR-012)
- T-123 — Setup steps for every target platform
- T-104 — Real compatibility tests
- T-125 — Setup automation in `scripts/`
- T-128 — Usage automation: `ai-dev` launcher, project template, git hooks, usage reports (RPT-013)
- T-129 — Rename this repository to `ai-dev-ecosystem` (ADR-017): done after version 0.8.0
- T-135 — Subagent and agent renderings for the five platforms, with the read-only mapping and the model tables (ADR-019, ADR-020)
- T-136 — Free and open-source models for each tier and role of options B and C (ADR-020)

Output

Tested setup recorded in `docs/setup/README.md` and `docs/setup/workstation.md`; setup automation in `scripts/`.

---

## Phase 9

Optimization

Starts after Phase 8 has a tested base environment (ADR-018). The installed environment (profiles, agents, skills, checks) is used on this repository to raise its quality.

Tasks

- T-130 — Architecture review of the repository: structure, ADR set, status model, folder layout
- T-131 — Documentation quality pass with the `docs` profile
- T-132 — Scripts: refactoring, tests, checks and continuous integration of the validators
- T-133 — Automation and workflows improved with what Phase 8 measured
- T-134 — Catalog consultation on GitHub: views of tools, skills and other resources by domain, platform and profile (Markdown in the repository; GitHub Pages only with express authorization)

Output

An optimized repository: reviewed architecture, cleaner documentation, tested scripts, improved flows and a catalog that is easy to browse on GitHub.

Phase review: `docs/reviews/phase-9-optimization-review.md` (written when the phase closes).
