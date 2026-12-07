---
id: MCP-004
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking", "docs/setup/workstation.md · Installed MCP Servers"]
---

# Sequential Thinking MCP

## Summary
Reasoning MCP that enhances structured step-by-step problem solving in AI workflows.

## At a Glance

| | |
|---|---|
| Category | MCP · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking |
| Documentation | https://github.com/modelcontextprotocol/servers/tree/main/src/sequentialthinking |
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
Improve structured reasoning and decomposition of complex tasks.

## Key Features
- Step-by-step reasoning
- Task decomposition support
- Structured thought processes
- Multi-stage problem solving

## Advantages
- Improves reasoning quality
- Reduces logical errors
- Enhances structured outputs

## Limitations
- Can increase latency
- Requires correct prompt framing

## Knowledge Extraction Score
8/10

## Architectural Role
Reasoning augmentation MCP

## Recommended Usage
Use for complex multi-step reasoning tasks

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001

## Notes
Supports advanced reasoning pipelines.

RPT-004 review (2026-12-02): Adopted in the RPT-004 architecture review (ADR-011). Declared compatibility before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.

</details>
