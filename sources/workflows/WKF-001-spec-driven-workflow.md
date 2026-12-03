---
id: WKF-001
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/obra/superpowers (section not documented)"
---

# Spec-Driven Workflow

## Summary
Specification-first development workflow adopted as the primary engineering methodology.

## At a Glance

| | |
|---|---|
| Category | Workflow |
| Priority | Critical |
| Repository | Superpowers |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | - ADR-001 |
| Last review | 2026-07-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Full |
| Claude Code | Not Verified | — | Full |
| Codex CLI | Not Verified | — | Full |
| Gemini CLI | Not Verified | — | Full |
| Cursor | Not Verified | — | Full |

<details>
<summary>Details</summary>

## Purpose
Establish a specification-driven process before implementation begins.

## Workflow
```text
Requirements
    ↓
Research
    ↓
Specification
    ↓
Architecture Review
    ↓
ADR Generation
    ↓
Implementation Plan
    ↓
Development
    ↓
Review
    ↓
Testing
    ↓
Documentation
    ↓
Deployment
```

## Key Principles
- Specification before implementation
- Small iterative changes
- Architecture-first decisions
- Continuous validation
- Documentation as part of development

## Inputs
- Research Reports
- ADRs
- Requirements
- Existing Knowledge Base

## Outputs
- Approved implementation plan
- Updated documentation
- Reusable knowledge

## Advantages
- Reduces implementation mistakes
- Improves consistency
- Promotes reusable knowledge
- Facilitates architecture reviews

## Limitations
- Requires upfront planning
- Less suitable for rapid prototyping

## Architectural Role
Primary workflow.

## Recommended Usage
Use for every new research and implementation cycle.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related Resources
- ECO-002
- MET-001
- Overlaps with MET-001, SKL-002, UTL-003: same concept (spec-driven development); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Official workflow for this repository.

</details>
