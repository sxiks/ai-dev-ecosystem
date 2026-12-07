---
id: UTL-003
kind: component
research_status: reviewed
decision: superseded
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Markdown & Spec Tools

## Summary
Former name of a Spec Kit entry. Superseded by MET-005 Spec Kit.

## At a Glance

| | |
|---|---|
| Category | Utilities |
| Priority | Low |
| Repository | https://github.com/github/spec-kit |
| Documentation | — |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Superseded by MET-005 | — |
| Claude Code | Not Verified | Superseded by MET-005 | — |
| Codex CLI | Not Verified | Superseded by MET-005 | — |
| Gemini CLI | Not Verified | Superseded by MET-005 | — |
| Grok Build | Not Verified | Superseded by MET-005 | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- The repository of this file is Spec Kit; it is now recorded as MET-005 (reference).
- Decision: superseded by MET-005 (RPT-005 review, 2026-12-03). Kept for history.
- Ratings declared before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI High, Cursor High.

## Earlier Content (recorded before the review)

## Purpose
Support structured specification-driven development workflows.

## Key Features
- Specification templates
- Structured development workflows
- Markdown-based engineering processes
- Standardized documentation systems

## Advantages
- Strong alignment with spec-driven development
- Improves consistency in engineering workflows
- Highly reusable structure

## Limitations
- Requires discipline in adoption
- Can increase documentation overhead

## Knowledge Extraction Score
9/10

## Architectural Role
Specification and workflow standardization layer

## Recommended Usage
Use for all spec-driven development processes

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001
- Overlaps with MET-001, WKF-001, SKL-002: same concept (spec-driven development); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Core utility for structured engineering workflows.

</details>
