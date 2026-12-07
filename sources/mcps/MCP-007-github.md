---
id: MCP-007
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/github/github-mcp-server", "docs/setup/workstation.md · Installed MCP Servers"]
---

# GitHub MCP

## Summary
MCP integration layer for interacting with GitHub repositories, issues and workflows.

## At a Glance

| | |
|---|---|
| Category | MCP · Domain: DevOps and infrastructure; cross-cutting |
| Priority | High |
| Repository | https://github.com/github/github-mcp-server |
| Documentation | https://docs.github.com/ |
| Related ADRs | ADR-001, ADR-011 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). Ratings declared before ADR-005, without evidence, are kept in the Notes.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-001, MCP servers) | Tools preserved; configuration format differs per platform |
| Claude Code | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-002, MCP servers) | Tools preserved; configuration format differs per platform |
| Codex CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-003, MCP servers) | Tools preserved; configuration format differs per platform |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-004, MCP servers) | Tools preserved; configuration format differs per platform |
| Grok Build | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-005, MCP servers) | Tools preserved; configuration format differs per platform |

<details>
<summary>Details</summary>

## Purpose
Enable AI agents to interact with GitHub repositories and development workflows.

## Key Features
- Repository interaction
- Issue tracking integration
- Pull request automation
- Workflow automation

## Advantages
- Deep GitHub integration
- Automation capabilities
- Essential for CI/CD workflows

## Limitations
- Requires authentication
- Rate limiting constraints

## Knowledge Extraction Score
9/10

## Architectural Role
Development workflow integration MCP

## Recommended Usage
Use for all repository-related automation tasks

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001

## Notes
Core integration layer for development lifecycle.

RPT-004 review (2026-12-02): Adopted in the RPT-004 architecture review (ADR-011). Declared compatibility before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI High, Gemini CLI Medium, Cursor High.

</details>
