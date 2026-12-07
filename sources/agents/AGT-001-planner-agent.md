---
id: AGT-001
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Planner Agent

## Summary
Agent responsible for structured planning of tasks, decomposition of objectives and definition of execution steps.

## At a Glance

| | |
|---|---|
| Category | Agents |
| Priority | High |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- Superseded by AGT-010 Planner (ECC) and the Superpowers writing-plans skill (WKF-001).


## Purpose
Break down complex tasks into structured, executable plans.

## Key Features
- Task decomposition
- Step sequencing
- Dependency identification
- Execution planning

## Inputs
- User objectives
- Context data
- Constraints

## Outputs
- Structured execution plan
- Task hierarchy
- Priority ordering

## Workflow Role
Initial orchestration layer

## Related Skills
- Task decomposition
- Spec-driven workflow

## Dependencies
None

## Failure Modes
- Overcomplex planning
- Missing constraints

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): AGT-010 (ECC `planner`); Superpowers `writing-plans` (ECO-002).

## Notes
Core orchestration agent extracted from Superpowers workflow model.

</details>
