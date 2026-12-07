---
id: WKF-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: ["https://github.com/obra/superpowers (skills at 22f0b46)", research/reports/RPT-005-engineering-utilities.md]
---

# Spec-Driven Workflow

## Summary
Superpowers' workflow: brainstorming, writing-plans, subagent-driven development with test-driven execution, code review and finishing a branch.

## At a Glance

| | |
|---|---|
| Category | Workflow · Domain: Cross-cutting |
| Priority | Critical |
| Repository | https://github.com/obra/superpowers (reviewed at `22f0b46`) |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-001 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: carried by Superpowers skills on every target platform (ECO-002) | — |
| Claude Code | Native | Documented, not tested: carried by Superpowers skills on every target platform (ECO-002) | — |
| Codex CLI | Native | Documented, not tested: carried by Superpowers skills on every target platform (ECO-002) | — |
| Gemini CLI | Native | Documented, not tested: carried by Superpowers skills on every target platform (ECO-002) | — |
| Grok Build | Native | Documented, not tested: carried by Superpowers skills on every target platform (ECO-002) | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- Source recorded: Superpowers skills brainstorming, writing-plans, subagent-driven-development, test-driven-development, requesting-code-review and finishing-a-development-branch.
- Used by the agent-based development flow (`docs/project/automation-flows.md`).
- Ratings declared before ADR-005, without evidence: OpenCode Full, Claude Code Full, Codex CLI Full, Gemini CLI Full, Cursor Full.

## Earlier Content (recorded before the review)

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
