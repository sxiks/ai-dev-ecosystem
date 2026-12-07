---
id: AGT-009
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Validation Agent

## Summary
Agent responsible for verifying correctness, constraints, and system rules compliance.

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
- Superseded by the Superpowers verification-before-completion skill and AGT-011 Code Reviewer.


## Purpose
Ensure output validity against rules engine and specifications.

## Key Features
- Rule validation
- Constraint checking
- Output verification
- Consistency enforcement

## Inputs
- Generated outputs
- System rules

## Outputs
- Validation report
- Error flags

## Workflow Role
Quality assurance layer

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): Superpowers `verification-before-completion` (ECO-002).
- Overlaps with AGT-003, AGT-007: same concept (review and validation); relation type (derived, forked, extended) not yet established (D-06).

## Notes
ECC validation core component.

</details>
