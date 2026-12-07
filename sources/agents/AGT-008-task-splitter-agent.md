---
id: AGT-008
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Task Splitter Agent

## Summary
Agent responsible for decomposing complex tasks into atomic executable units.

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
- Superseded by the Superpowers writing-plans skill and AGT-010 Planner.


## Purpose
Break execution units into minimal independent tasks.

## Key Features
- Atomic decomposition
- Dependency mapping
- Parallelization readiness
- Granular task structuring

## Inputs
- Complex tasks
- Execution plans

## Outputs
- Atomic task list
- Dependency graph

## Workflow Role
Pre-execution decomposition layer

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): Superpowers `writing-plans` and `subagent-driven-development` (ECO-002).

## Notes
Core ECC decomposition agent.

</details>
