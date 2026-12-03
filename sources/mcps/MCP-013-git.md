---
id: MCP-013
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011]
---

# Git MCP Server

## Summary
Reference MCP server to read, search and change Git repositories.

## Repository
https://github.com/modelcontextprotocol/servers — `src/git` (reviewed at `b502fd9`)

## Official Documentation
https://github.com/modelcontextprotocol/servers#readme

## Category
MCP Servers · Domain: Backend

## Priority
Medium

## Purpose
Reference MCP server to read, search and change Git repositories.

## Key Features
- Status, diff, log, commit and branch tools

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
- Write operations must respect the repository's rules: no commit or push without approval

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related ADRs
ADR-011

## Related Resources
—

## Last Review
2026-12-02

## Notes
License: MIT and Apache 2.0 (licensing transition). Not installed by this repository yet; installation belongs to the setup automation (ADR-007, T-125). Mods and plugins run with the user's permissions: review their source (for Claude Code, `claude plugin validate`) before installing (ADR-011).
