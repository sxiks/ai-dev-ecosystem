---
id: AGT-002
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Builder Agent

## Summary
Agent responsible for implementing planned tasks into executable outputs.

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
| Codex CLI | Not Verified | — | High |
| Gemini CLI | Not Verified | — | Medium |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- Superseded by Superpowers subagent-driven development (WKF-001, ECO-002).


## Purpose
Translate structured plans into working implementations.

## Key Features
- Code generation
- Task execution
- Implementation following specs
- Iterative development

## Inputs
- Execution plan
- Specifications
- Constraints

## Outputs
- Implemented artifacts
- Code modules
- Functional components

## Workflow Role
Execution layer

## Related Skills
- Iterative refinement
- Spec-driven execution

## Dependencies
Planner Agent

## Failure Modes
- Deviation from spec
- Incomplete implementation

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): Superpowers implementer prompt in `subagent-driven-development` (ECO-002).

## Notes
Core execution agent.

</details>
