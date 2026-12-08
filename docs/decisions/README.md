# Architecture Decision Records (ADRs)

This directory contains every permanent architectural decision adopted by the project.

Each ADR documents:

- Context
- Decision
- Consequences

The ADRs represent the official source of truth for architectural decisions.

---

## Index

| ADR | Title | Status | Components it governs |
|------|-------|--------|-----------------------|
| ADR-001 | [Primary Engineering Methodology](./ADR-001-primary-ecosystem.md) | Accepted | ECO-002 Superpowers: workflow agents, skills and subagents |
| ADR-002 | [Selective ECC Adoption](./ADR-002-selective-ecc-adoption.md) | Accepted | ECO-003 ECC: curated components only |
| ADR-003 | [GStack Reference Only](./ADR-003-gstack-reference-only.md) | Accepted | ECO-001 GStack: reference knowledge |
| ADR-004 | [Resource Lifecycle and Status Vocabulary](./ADR-004-resource-lifecycle.md) | Accepted (amended by ADR-022) | Front matter of every resource file |
| ADR-005 | [Multi-Platform Component Model](./ADR-005-multi-platform-component-model.md) | Accepted (amended by ADR-007, ADR-012, ADR-019 and ADR-021) | Platform Compatibility of every resource file; PLT-001 to PLT-005 |
| ADR-006 | [Models Layer](./ADR-006-models-layer.md) | Accepted (amended on 2026-12-06, by ADR-020 and ADR-022) | MDL-001 to MDL-006, MDL-008, UTL-018, UTL-020; model responsibilities (ADR-020) |
| ADR-007 | [Platform Setup Automation in This Repository](./ADR-007-platform-setup-automation.md) | Accepted (amended by ADR-017, ADR-022 and ADR-024) | `docs/setup/`, `scripts/` (T-125); supersedes MET-003 |
| ADR-008 | [Agent Layer Composition](./ADR-008-agent-layer-composition.md) | Accepted (amended by ADR-009 and ADR-019) | Superpowers workflow subagents; AGT-010 to AGT-016 |
| ADR-009 | [Development Domain Coverage](./ADR-009-development-domain-coverage.md) | Accepted | Ten domains; AGT-017 to AGT-028, AGT-034 to AGT-040 |
| ADR-010 | [Skill Layer Composition](./ADR-010-skill-layer-composition.md) | Accepted (amended on 2026-12-06: license evidence) | SKL-001, SKL-009 to SKL-036 |
| ADR-011 | [Plugin, MCP Server and Mod Layer](./ADR-011-plugin-mcp-mod-layer.md) | Accepted (amended by ADR-012 and ADR-013) | PLG-001, PLG-015 to PLG-022; MCP-004 to MCP-007, MCP-012 to MCP-022, MCP-028, MCP-030 |
| ADR-012 | [OpenCode 2 as the OpenCode Target](./ADR-012-opencode-2-target.md) | Accepted (amended by ADR-015) | PLT-001 and every OpenCode compatibility row; MOD-012 rejected |
| ADR-013 | [Mods as Their Own Layer](./ADR-013-mod-layer.md) | Accepted | MOD-001 to MOD-011, MOD-013 to MOD-020 |
| ADR-014 | [Setup Phase and Automation Flows in the Roadmap](./ADR-014-setup-phase-and-automation-flows.md) | Accepted (amended by ADR-018 and ADR-022) | Phase 8; T-104, T-122, T-123, T-125, T-127 |
| ADR-015 | [Language Servers and Command-Line Checks per Domain](./ADR-015-language-servers-and-checks.md) | Accepted (amended on 2026-12-06: dynamic and dependency checks) | LSP-001 to LSP-006, UTL-009 to UTL-017, UTL-031 to UTL-035, PLG-024 |
| ADR-016 | [Prefixes for References and Prompts](./ADR-016-reference-and-prompt-prefixes.md) | Accepted (amended by ADR-019) | REF-001 to REF-005, PRM-001 |
| ADR-017 | [Repository Map](./ADR-017-repository-map.md) | Accepted (amended by ADR-022) | Repository responsibilities; `ai-workspace` not created; planned AI experimentation repository |
| ADR-018 | [Optimization Phase (Phase 9)](./ADR-018-optimization-phase.md) | Accepted | Phase 9; T-130 to T-134 |
| ADR-019 | [Subagent Layer](./ADR-019-subagent-layer.md) | Accepted | SAG-001 to SAG-028; AGT-041 to AGT-043; Invocation of agents and subagents |
| ADR-020 | [Model Assignment by Provider](./ADR-020-model-assignment.md) | Accepted | Model assignment of every agent, subagent and profile; T-135, T-136 |
| ADR-021 | [Grok Build as the Fifth Target Platform](./ADR-021-grok-build-platform.md) | Accepted | PLT-005 (formerly Cursor) |
| ADR-022 | [Public Project Scope: No Personal Environment Data](./ADR-022-public-project-scope.md) | Accepted | Every document; `environment` field removed; `docs/setup/requirements.md` |
| ADR-023 | [Multiple Profiles per Project](./ADR-023-multiple-profiles-per-project.md) | Accepted | Usage guide sections 0, 3, 4 and 13; `ai-dev` launcher (T-128) |
| ADR-024 | [Setup Installer Layout and Manifest](./ADR-024-setup-installer-layout.md) | Accepted | `scripts/ai_dev_setup.py`, `scripts/setup/` (T-125) |

New ADRs start from [templates/decisions/adr-template.md](../../templates/decisions/adr-template.md).

---

## Workflow

ADRs are created in the "ADR (when needed)" step of the phase workflow.

See [docs/project/how-it-works.md](../project/how-it-works.md) for the workflow.
