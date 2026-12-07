---
id: MCP-024
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# 21st.dev Magic MCP

## Summary
MCP server that searches and generates UI components from the 21st.dev registry inside coding agents.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · UI components · Domain: Frontend |
| Priority | Low |
| Repository | https://github.com/21st-dev/magic-mcp |
| Documentation | https://github.com/21st-dev/magic-mcp#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Not listed by the source | — |
| Claude Code | Fully Compatible | Documented, not tested: listed by the source; the platform configures MCP servers (PLT-002, MCP servers) | Needs an API key from 21st.dev |
| Codex CLI | Fully Compatible | Documented, not tested: listed by the source; the platform configures MCP servers (PLT-003, MCP servers) | Needs an API key from 21st.dev |
| Gemini CLI | Not Verified | Not listed by the source | — |
| Grok Build | Fully Compatible | Documented, not tested: listed by the source; the platform configures MCP servers (PLT-005, MCP servers) | Needs an API key from 21st.dev |

<details>
<summary>Details</summary>

## Key Features
- `/ui` component generation and search

## Limitations
- Needs a 21st.dev API key (environment variable)

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT (client). Reference: depends on the 21st.dev service.
</details>
