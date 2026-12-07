---
id: MCP-025
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# Bencho MCP

## Summary
Library of interactive React blocks and interface sounds; its MCP server is included only in the paid plan.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · UI blocks · Domain: Frontend |
| Priority | Low |
| Repository | https://bencho.dev (no public repository) |
| Documentation | https://bencho.dev |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Not listed by the source | — |
| Claude Code | Not Verified | Not listed by the source | — |
| Codex CLI | Not Verified | Not listed by the source | — |
| Gemini CLI | Not Verified | Not listed by the source | — |
| Grok Build | Not Verified | Not listed by the source | — |

<details>
<summary>Details</summary>

## Key Features
- Interactive React blocks and sounds

## Limitations
- MCP access only with Bencho Pro

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
Free blocks are MIT; Pro is paid. Reference.
</details>
