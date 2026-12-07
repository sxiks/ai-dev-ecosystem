---
id: ECO-001
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence:
  - "research/reports/RPT-001-ecosystems.md"
  - "docs/reviews/RPT-001-architecture-review.md"
  - "docs/decisions/ADR-003-gstack-reference-only.md"
---

# GStack

## Summary
AI coding workflow ecosystem focused on opinionated CLI-driven development patterns.

## At a Glance

| | |
|---|---|
| Category | Ecosystem |
| Priority | Low |
| Repository | https://github.com/garrytan/gstack |
| Documentation | https://github.com/garrytan/gstack |
| Related ADRs | ADR-003 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Partial |
| Claude Code | Not Verified | — | Partial |
| Codex CLI | Not Verified | — | Unknown |
| Gemini CLI | Not Verified | — | Unknown |
| Grok Build | Not Verified | — | Partial |

<details>
<summary>Details</summary>

## Purpose
Serve as reference material for workflow patterns and structural ideas.

## Key Features
- CLI-based workflow structure
- Opinionated agent execution patterns
- Integrated task flow design

## Advantages
- Well structured workflow examples
- Clear task decomposition patterns

## Limitations
- Highly opinionated architecture
- Limited portability across ecosystems
- Overlaps with other agent frameworks

## Knowledge Extraction Score
6/10

## Architectural Role
Reference knowledge source only

## Recommended Usage
Study for ideas only. Do not adopt as base system.

## Adoption Decision
Rejected as primary ecosystem. Reference-only usage approved.

## Related Resources
RPT-001

## Notes
Use only for conceptual comparison with Superpowers and ECC.

</details>
