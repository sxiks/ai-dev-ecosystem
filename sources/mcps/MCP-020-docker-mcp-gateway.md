---
id: MCP-020
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Docker MCP Gateway

## Summary
Docker CLI plugin (`docker-mcp`) that runs and manages MCP servers from the Docker MCP Catalog, in Docker Desktop or alone.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Domain: DevOps and infrastructure |
| Priority | Low |
| Repository | https://github.com/docker/mcp-gateway (reviewed at `4b5180c`) |
| Documentation | https://github.com/docker/mcp-gateway#readme |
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
- Runs MCP servers in containers
- Catalog of MCP servers

## Limitations
- Adds Docker as a dependency for MCP servers

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: MIT.

</details>
