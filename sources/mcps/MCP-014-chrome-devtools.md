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

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Domain: Frontend; UI/UX design |
| Priority | Medium |
| Repository | https://github.com/ChromeDevTools/chrome-devtools-mcp (reviewed at `7f09037`) |
| Documentation | https://github.com/ChromeDevTools/chrome-devtools-mcp#readme |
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
- Browser control and inspection through Chrome DevTools
- Available as MCP server and CLI

## Limitations
- Overlaps with Playwright MCP (MCP-005); Chrome DevTools adds inspection and performance data

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
—

## Notes
License: Apache 2.0.

</details>
