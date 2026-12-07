---
id: AGT-003
kind: conceptual-pattern
research_status: reviewed
decision: superseded
environment: unknown
evidence: []  # source section not documented (ADR-004, D-02)
---

# Review Agent

## Summary
Agent responsible for validating outputs against specifications and quality standards.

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
- Superseded by AGT-011 Code Reviewer (ECC).


## Purpose
Ensure correctness, quality and alignment with requirements.

## Key Features
- Code review
- Quality validation
- Spec compliance checks
- Error detection

## Inputs
- Generated artifacts
- Specifications
- Rules engine constraints

## Outputs
- Review reports
- Issues list
- Improvement suggestions

## Workflow Role
Validation layer

## Related Skills
- Context compression
- Iterative refinement

## Dependencies
Builder Agent

## Failure Modes
- Overstrict validation
- False positives

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): AGT-011 (ECC `code-reviewer`); Superpowers code reviewer in `requesting-code-review` (ECO-002).
- Overlaps with AGT-007, AGT-009: same concept (review and validation); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Quality assurance layer.

</details>
