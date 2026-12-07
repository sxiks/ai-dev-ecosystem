---
id: WKF-002
kind: component
research_status: reviewed
decision: superseded
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Research to Adoption Workflow

## Summary
The repository's research-to-adoption workflow. Superseded by `docs/project/how-it-works.md`, its canonical description.

## At a Glance

| | |
|---|---|
| Category | Workflow · Domain: Cross-cutting |
| Priority | Low |
| Repository | This repository |
| Documentation | ../../docs/project/how-it-works.md |
| Related ADRs | ADR-014 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Superseded: repository process, not a component | — |
| Claude Code | Not Verified | Superseded: repository process, not a component | — |
| Codex CLI | Not Verified | Superseded: repository process, not a component | — |
| Gemini CLI | Not Verified | Superseded: repository process, not a component | — |
| Grok Build | Not Verified | Superseded: repository process, not a component | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- The workflow is this repository's own phase workflow, already canonical in `docs/project/how-it-works.md`; its automation is designed in `docs/project/automation-flows.md`.
- Decision: superseded (RPT-005 review, 2026-12-03). Kept for history.
- Ratings declared before ADR-005, without evidence: OpenCode Full, Claude Code Full, Codex CLI Full, Gemini CLI Full, Cursor Full.

## Earlier Content (recorded before the review)

## Purpose
Standardize how external research becomes part of the knowledge base.

## Workflow
```text
Research Sources
        ↓
Prompt B
        ↓
Claude Investigation
        ↓
Research Report
        ↓
Architecture Review
        ↓
ADR Creation
        ↓
Knowledge Base Update
        ↓
Implementation Planning
        ↓
Environment Adoption
        ↓
Continuous Review
```

## Validation Gates
- Research completed
- Sources verified
- ADR approved
- Documentation updated
- Components indexed

## Advantages
- Repeatable process
- Complete traceability
- Architecture-first decisions
- Prevents undocumented implementations

## Limitations
- Requires disciplined documentation

## Architectural Role
Research governance workflow.

## Recommended Usage
Apply to every research phase.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related ADRs
- ADR-001
- ADR-002
- ADR-003

## Related Resources
- RPT-001
- Research Protocol

## Notes
Mandatory workflow for future research phases.

</details>
