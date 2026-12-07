---
id: MCP-026
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md, ADR-011]
---

# shadcn MCP server

## Summary
Local MCP server of the shadcn CLI that lets the agent search, browse and install components from shadcn/ui and other registries.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · UI components · Domain: Frontend; UI/UX design |
| Priority | Medium |
| Repository | https://github.com/shadcn-ui/ui — `packages/shadcn` (reviewed at `4057453`) |
| Documentation | https://ui.shadcn.com/docs/mcp |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: `shadcn mcp init --client opencode` writes the OpenCode 1 form (`mcp.shadcn` in `opencode.json`); on OpenCode 2 the entry is written by hand under `mcp.servers` (ADR-012) | Same tools |
| Claude Code | Fully Compatible | Documented, not tested: `shadcn mcp init --client claude` (docs/mcp) | — |
| Codex CLI | Fully Compatible | Documented, not tested: `shadcn mcp init --client codex` (docs/mcp) | — |
| Gemini CLI | Adaptable | Documented, not tested: no `init` client for Gemini CLI; the local server `npx shadcn mcp` is added to Gemini CLI's MCP settings by hand (PLT-004) | Same tools |
| Grok Build | Fully Compatible | Documented, not tested: `shadcn mcp init --client cursor` (docs/mcp) | — |

<details>
<summary>Details</summary>

## Key Features
- Search and install components from registries

## Limitations
- Runs `npx shadcn` (npm download)

## Related Resources
SKL-054.

## Notes
License: MIT.
</details>
