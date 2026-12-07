---
id: SKL-002
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Spec Driven Workflow Skill

## Summary
Skill enabling execution based strictly on structured specifications rather than ad-hoc instructions.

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
| Gemini CLI | Not Verified | — | High |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- Conceptual pattern recorded on 2026-07 before its sources were researched; never adopted.
- Superseded by the Superpowers brainstorming and writing-plans skills (MET-001, WKF-001).


## Purpose
Enforce specification-first development methodology.

## Key Features
- Spec interpretation
- Constraint enforcement
- Structured execution flow
- Deterministic outputs

## Inputs
- Specifications
- Requirements
- Constraints

## Outputs
- Structured execution alignment
- Reduced ambiguity outputs

## Workflow Role
Methodology layer

## Related Agents
- Planner Agent
- Builder Agent

## Dependencies
None

## Failure Modes
- Over-rigid execution
- Misinterpretation of specs

## Related Resources
- Concrete components (RPT-003 architecture review, 2026-12-02): Superpowers `writing-plans` and `executing-plans` (ECO-002); spec tools OpenSpec and Spec Kit are researched in Phase 5.
- Overlaps with MET-001, WKF-001, UTL-003: same concept (spec-driven development); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Core methodology extracted from Superpowers framework.

</details>
