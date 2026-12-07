---
id: MCP-012
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Filesystem MCP Server

## Summary
Reference MCP server for file operations limited to allowed directories.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/modelcontextprotocol/servers — `src/filesystem` (reviewed at `b502fd9`) |
| Documentation | https://github.com/modelcontextprotocol/servers#readme |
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
- Read, write and search files inside allowed directories

## Limitations
- Installed in the workstation with an open issue (`docs/setup/workstation.md`)
- Overlaps with the file tools of every platform

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: MIT and Apache 2.0 (licensing transition).

</details>
