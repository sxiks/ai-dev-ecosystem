---
id: MCP-018
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# dbt MCP Server

## Summary
MCP server that gives agents the context of a dbt project in dbt Core, dbt Fusion and dbt Platform.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Domain: Data engineering |
| Priority | Low |
| Repository | https://github.com/dbt-labs/dbt-mcp (reviewed at `7c7e29e`) |
| Documentation | https://github.com/dbt-labs/dbt-mcp#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-001, MCP servers) | Tools preserved; configuration format differs per platform |
| Claude Code | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-002, MCP servers) | Tools preserved; configuration format differs per platform |
| Codex CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-003, MCP servers) | Tools preserved; configuration format differs per platform |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-004, MCP servers) | Tools preserved; configuration format differs per platform |
| Grok Build | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-005, MCP servers) | Tools preserved; configuration format differs per platform |

<details>
<summary>Details</summary>

## Key Features
- dbt project context and tools

## Limitations
- dbt Platform features need an account

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
