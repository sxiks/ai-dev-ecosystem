---
id: MET-003
kind: component
research_status: reviewed
decision: superseded
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Bootstrap Philosophy

## Summary
Build reusable foundations before specialized components. Superseded by ADR-007, the project's setup-from-a-clean-machine decision.

## At a Glance

| | |
|---|---|
| Category | Methodology · Domain: Cross-cutting |
| Priority | Low |
| Repository | Not found in Superpowers (checked at `22f0b46`) |
| Documentation | — |
| Related ADRs | ADR-007 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Superseded: no source | — |
| Claude Code | Not Verified | Superseded: no source | — |
| Codex CLI | Not Verified | Superseded: no source | — |
| Gemini CLI | Not Verified | Superseded: no source | — |
| Grok Build | Not Verified | Superseded: no source | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- Not found in Superpowers; the project's version is ADR-007 (setup from a clean machine; only tested steps are automated).
- Decision: superseded by ADR-007 (RPT-005 review, 2026-12-03). Kept for history.
- Ratings declared before ADR-005, without evidence: OpenCode Full, Claude Code Full, Codex CLI Full, Gemini CLI Full, Cursor Full.

## Earlier Content (recorded before the review)

## Purpose
Build reusable infrastructure before adding specialized components.

## Core Principles
- Foundation first.
- Reusable architecture.
- Progressive expansion.
- Knowledge preservation.
- Continuous refinement.

## Bootstrap Flow
```text
Architecture
    ↓
Knowledge Base
    ↓
Reusable Components
    ↓
Implementation
    ↓
Automation
    ↓
Optimization
```

## Advantages
- Reduces technical debt.
- Promotes reuse.
- Simplifies maintenance.
- Encourages modular growth.

## Limitations
- Slower initial progress.
- Requires architectural discipline.

## Knowledge Extraction Score
10/10

## Architectural Role
Repository growth strategy.

## Recommended Usage
Apply when expanding the knowledge base.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related Resources
- ECO-002
- WKF-001

## Notes
Defines the long-term evolution strategy of the repository.

</details>
