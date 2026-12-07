---
id: SKL-062
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-009-documentation-tools.md, docs/reviews/RPT-009-architecture-review.md]
---

# humanizer (blader)

## Summary
Skill that removes signs of AI-generated writing from text.

## At a Glance

| | |
|---|---|
| Category | Skills · Writing · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/blader/humanizer (reviewed at `a32f244`) |
| Documentation | https://github.com/blader/humanizer#readme |
| Related ADRs | ADR-010 |
| Last review | 2026-12-04 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Reference, not installed | — |
| Claude Code | Not Verified | Reference, not installed | — |
| Codex CLI | Not Verified | Reference, not installed | — |
| Gemini CLI | Not Verified | Reference, not installed | — |
| Grok Build | Not Verified | Reference, not installed | — |

<details>
<summary>Details</summary>

## Key Features
- Claude Code and Cursor plugins

## Limitations
- Overlaps with SKL-059

## Notes
License: MIT. Reference.
</details>
