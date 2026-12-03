---
id: MCP-005
kind: component
research_status: reviewed
decision: adopted
environment: installed
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/microsoft/playwright-mcp", "research/research-environment.md · Installed MCP Servers"]
---

# Playwright MCP

## Summary
Automation MCP enabling browser-based testing and interaction workflows.

## Repository
https://github.com/microsoft/playwright-mcp

## Official Documentation
https://github.com/microsoft/playwright-mcp

## Category
MCP · Domain: Frontend; UI/UX design

## Priority
High

## Purpose
Enable automated browser interaction and testing for AI-driven workflows.

## Key Features
- Browser automation
- End-to-end testing
- UI interaction simulation
- Cross-browser support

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
- Reliable automation layer
- Strong testing capabilities
- Widely adopted tool

## Limitations
- Requires setup overhead
- Resource intensive

## Knowledge Extraction Score
9/10

## Architectural Role
Automation and testing MCP

## Recommended Usage
Use for validation, testing and UI automation tasks

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related ADRs
ADR-001, ADR-011

## Related Resources
RPT-001
- Overlaps with MCP-001, MCP-011: same concept (browser automation); relation type (derived, forked, extended) not yet established (D-06).

## Last Review
2026-12-02

## Notes
Critical for automated validation workflows.

RPT-004 review (2026-12-02): Adopted in the RPT-004 architecture review (ADR-011). Declared compatibility before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.
