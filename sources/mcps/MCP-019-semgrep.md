---
id: MCP-019
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Semgrep MCP Server

## Summary
Semgrep's MCP server, now shipped inside the `semgrep` binary; the standalone repository is deprecated.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/semgrep/semgrep — `cli/src/semgrep/mcp` (moved there from `semgrep/mcp`, deprecated) |
| Documentation | https://github.com/semgrep/semgrep#readme |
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
- Static analysis scans exposed as MCP tools

## Limitations
- License of the main `semgrep` repository not verified in this phase
- Pairs with the `semgrep` skill (SKL-020)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Not verified in this phase (the standalone repository `semgrep/mcp` was MIT).

</details>
