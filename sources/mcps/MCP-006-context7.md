---
id: MCP-006
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/upstash/context7", "research/research-environment.md · Installed MCP Servers"]
---

# Context7 MCP

## Summary
MCP server providing contextual retrieval and structured context injection for AI coding workflows.

## Repository
https://github.com/upstash/context7

## Official Documentation
https://github.com/upstash/context7

## Category
MCP · Domain: AI engineering; cross-cutting

## Priority
Critical

## Purpose
Provide structured context retrieval for AI agents within development workflows.

## Key Features
- Context retrieval system
- Structured knowledge injection
- Integration with AI coding agents
- Memory augmentation support

## Platform Compatibility

Values follow ADR-005. Ratings declared before ADR-005, without evidence, are kept in the Notes.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-001, MCP servers) | Tools preserved; configuration format differs per platform |
| Claude Code | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-002, MCP servers) | Tools preserved; configuration format differs per platform |
| Codex CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-003, MCP servers) | Tools preserved; configuration format differs per platform |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-004, MCP servers) | Tools preserved; configuration format differs per platform |
| Cursor | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-005, MCP servers) | Tools preserved; configuration format differs per platform |

## Advantages
- Improves contextual accuracy
- Reduces hallucination risk
- Strong integration with agent systems

## Limitations
- Requires proper indexing
- Dependent on external context sources

## Knowledge Extraction Score
9/10

## Architectural Role
Core context provider MCP

## Recommended Usage
Use as primary context retrieval system for AI workflows

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related ADRs
ADR-001, ADR-011

## Related Resources
RPT-001

## Last Review
2026-12-02

## Notes
Core dependency for multi-agent reasoning systems.

RPT-004 review (2026-12-02): Adopted in the RPT-004 architecture review (ADR-011). Declared compatibility before ADR-005, without evidence: OpenCode Native, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.
