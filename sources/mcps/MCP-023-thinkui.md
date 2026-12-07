---
id: MCP-023
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# ThinkUI MCP

## Summary
Hosted MCP server and agent skill that supply UI references captured from live products, with source and license attached.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Hosted design references · Domain: UI/UX design |
| Priority | Low |
| Repository | https://thinkui.xyz (no public repository) |
| Documentation | https://thinkui.xyz/docs |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Not listed by the source | — |
| Claude Code | Fully Compatible | Documented, not tested: listed by the source; the platform configures MCP servers (PLT-002, MCP servers) | Remote server with a bearer key |
| Codex CLI | Not Verified | Not listed by the source | — |
| Gemini CLI | Not Verified | Not listed by the source | — |
| Grok Build | Fully Compatible | Documented, not tested: listed by the source; the platform configures MCP servers (PLT-005, MCP servers) | Remote server with a bearer key |

<details>
<summary>Details</summary>

## Key Features
- UI references, components, animated icons

## Limitations
- Freemium hosted service; not open source

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
Reference: does not meet the OSI license rule of ADR-011.
</details>
