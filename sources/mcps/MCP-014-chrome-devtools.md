---
id: MCP-014
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Chrome DevTools MCP

## Summary
Lets a coding agent control and inspect a live Chrome browser, as an MCP server or a CLI.

## Repository
https://github.com/ChromeDevTools/chrome-devtools-mcp (reviewed at `7f09037`)

## Official Documentation
https://github.com/ChromeDevTools/chrome-devtools-mcp#readme

## Category
MCP Servers · Domain: Frontend

## Priority
Medium

## Purpose
Lets a coding agent control and inspect a live Chrome browser, as an MCP server or a CLI.

## Key Features
- Browser control and inspection through Chrome DevTools
- Available as MCP server and CLI

## Platform Compatibility

Values follow ADR-005. Every value other than Not Verified needs evidence; evidence taken only from documentation is marked as documented, not tested.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-001, MCP servers) | Tools preserved; configuration format differs per platform |
| Claude Code | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-002, MCP servers) | Tools preserved; configuration format differs per platform |
| Codex CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-003, MCP servers) | Tools preserved; configuration format differs per platform |
| Gemini CLI | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-004, MCP servers) | Tools preserved; configuration format differs per platform |
| Cursor | Fully Compatible | Documented, not tested: the platform configures MCP servers (PLT-005, MCP servers) | Tools preserved; configuration format differs per platform |

## Adapter Requirements
Server entry written in each platform's MCP configuration (PLT-001 to PLT-005, MCP servers); credentials come from environment variables and are never stored in this repository (ADR-007).

## Advantages
- Selected in the RPT-004 architecture review (ADR-011)

## Limitations
- Overlaps with Playwright MCP (MCP-005); Chrome DevTools adds inspection and performance data

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
—

## Last Review
2026-12-02

## Notes
License: Apache 2.0. Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
