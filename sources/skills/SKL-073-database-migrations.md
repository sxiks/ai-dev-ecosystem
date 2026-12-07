---
id: SKL-073
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/affaan-m/ECC]
---

# Database Migrations (ECC)

## Summary
Safe, reversible database migrations for PostgreSQL and common ORMs.

## At a Glance

| | |
|---|---|
| Category | Skills · Domain: Backend, Data engineering |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `skills/database-migrations/SKILL.md` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/ECC |
| Related ADRs | ADR-002, ADR-010 |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Claude Code | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Codex CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |
| Grok Build | Fully Compatible | Documented, not tested: the platform reads `SKILL.md` skills | — |

<details>
<summary>Details</summary>

## Key Features
- Expand-contract, batched backfills, Prisma and Drizzle workflows

## Limitations
- —

## Notes
License: MIT.
</details>
