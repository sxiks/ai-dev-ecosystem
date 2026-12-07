---
id: AGT-035
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-013-coverage-closure.md, https://github.com/affaan-m/ECC]
---

# Database Reviewer (ECC)

## Summary
Reviews PostgreSQL schemas, queries and migrations.

## At a Glance

| | |
|---|---|
| Category | Agents · Domain: Data engineering, Backend |
| Priority | Medium |
| Repository | https://github.com/affaan-m/ECC — `agents/database-reviewer.md` (reviewed at `4adeee6`) |
| Documentation | https://github.com/affaan-m/ECC |
| Related ADRs | ADR-002, ADR-009 |
| Invocation | both (ADR-019) |
| Model assignment | C: main · B: review (ADR-020) |
| Last review | 2026-12-06 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |
| Claude Code | Native | Documented, not tested: written in the Claude Code agent format (ECC agent) | — |
| Codex CLI | Adaptable | Documented, not tested: converted to a standalone TOML agent in `.codex/agents/` (`name`, `description`, `developer_instructions`; PLT-003, RPT-014) | Prompt carried over as `developer_instructions`; tool allowlist not carried over; `model` set by ADR-020 |
| Gemini CLI | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |
| Grok Build | Adaptable | Documented, not tested: Markdown agent with YAML front matter, adapted to the platform's agent format by the setup automation (ADR-007) | Tool allowlist and `model:` field not carried over |

<details>
<summary>Details</summary>

## Key Features
- Schema, index, query and RLS review

## Limitations
- PostgreSQL only
- Overlaps AGT-015 SQL Pro

## Notes
License: MIT. Selective: PostgreSQL projects.
</details>
