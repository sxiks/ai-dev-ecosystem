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

## Repository
https://github.com/modelcontextprotocol/servers — `src/filesystem` (reviewed at `b502fd9`)

## Official Documentation
https://github.com/modelcontextprotocol/servers#readme

## Category
MCP Servers · Domain: Cross-cutting

## Priority
Medium

## Purpose
Reference MCP server for file operations limited to allowed directories.

## Key Features
- Read, write and search files inside allowed directories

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
- Installed in the workstation with an open issue (`research/research-environment.md`)
- Overlaps with the file tools of every platform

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
