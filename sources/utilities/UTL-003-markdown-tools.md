---
id: UTL-003
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/github/spec-kit"
---

# Markdown & Spec Tools

## Summary
Collection of tools for structured specification management and markdown-based engineering workflows.

## At a Glance

| | |
|---|---|
| Category | Utilities |
| Priority | High |
| Repository | https://github.com/github/spec-kit |
| Documentation | https://github.com/github/spec-kit |
| Related ADRs | ADR-001 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | High |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Support structured specification-driven development workflows.

## Key Features
- Specification templates
- Structured development workflows
- Markdown-based engineering processes
- Standardized documentation systems

## Advantages
- Strong alignment with spec-driven development
- Improves consistency in engineering workflows
- Highly reusable structure

## Limitations
- Requires discipline in adoption
- Can increase documentation overhead

## Knowledge Extraction Score
9/10

## Architectural Role
Specification and workflow standardization layer

## Recommended Usage
Use for all spec-driven development processes

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001
- Overlaps with MET-001, WKF-001, SKL-002: same concept (spec-driven development); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Core utility for structured engineering workflows.

</details>
