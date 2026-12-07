---
id: SKL-003
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Task Decomposition Skill

## Summary
Skill for breaking down complex problems into smaller executable units.

## At a Glance

| | |
|---|---|
| Category | Skills |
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
- Superseded by the Superpowers writing-plans skill.


## Purpose
Improve clarity and execution efficiency by decomposition.

## Key Features
- Hierarchical breakdown
- Dependency mapping
- Modular task creation
- Complexity reduction

## Inputs
- Complex tasks
- Objectives

## Outputs
- Structured subtasks
- Execution hierarchy

## Workflow Role
Planning enhancement layer

## Related Agents
- Planner Agent

## Dependencies
None

## Failure Modes
- Over-decomposition
- Loss of global context

## Related Resources
- Concrete components (RPT-003 architecture review, 2026-12-02): Superpowers `writing-plans` (ECO-002).

## Notes
Core planning augmentation skill.

</details>
