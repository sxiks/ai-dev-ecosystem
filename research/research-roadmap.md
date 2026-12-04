# Research Roadmap

This document defines the order in which the complete ecosystem will be investigated.

---

Version: v2.9
Last Updated: 2026-12-03

Eight phases: seven approved on 2026-11-13 (architectural reconciliation, AD-1) and Phase 8 added on 2026-12-03 (ADR-014). Version v1.0 had five phases and a final phase: Phase 4 was Plugins only (`RPT-004-plugins.md`) and Phase 5 was Utilities only (`RPT-005-utilities.md`).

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

Three iterations (maintainer decision of 2026-12-03): Iteration 1, models (T-121, `RPT-007-models.md`); Iteration 2, alternative coding agents and development environments (T-124, `RPT-008-alternative-platforms.md`); Iteration 3, documentation tools (maintainer request of 2026-12-04, `RPT-009-documentation-tools.md`); Iteration 4, the consolidation below. In the consolidation, overlapping components are marked with when to use each; nothing is removed.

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

Tasks

- T-127 — Migration of the test machines to OpenCode 2 (ADR-012)
- T-123 — Setup steps for every target platform
- T-104 — Real compatibility tests
- T-125 — Setup automation in `scripts/`

Output

Tested setup recorded in `docs/setup/README.md` and `docs/setup/workstation.md`; setup automation in `scripts/`.
