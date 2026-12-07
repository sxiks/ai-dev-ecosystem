---
id: SKL-004
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Iterative Refinement Skill

## Summary
Skill for progressively improving outputs through multiple controlled iterations.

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
- Superseded by the Superpowers test-driven-development and requesting-code-review skills.


## Purpose
Enhance output quality through iterative improvement cycles.

## Key Features
- Iterative enhancement
- Feedback incorporation
- Progressive optimization
- Error correction loops

## Inputs
- Initial outputs
- Feedback signals

## Outputs
- Improved versions
- Refined artifacts

## Workflow Role
Optimization layer

## Related Agents
- Review Agent
- Builder Agent

## Dependencies
None

## Failure Modes
- Infinite loops
- Overfitting to feedback

## Related Resources
- Concrete components (RPT-003 architecture review, 2026-12-02): Superpowers `executing-plans` and review loops in `subagent-driven-development` (ECO-002).

## Notes
Core refinement mechanism.

</details>
