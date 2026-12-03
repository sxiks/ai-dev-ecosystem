---
id: AGT-007
kind: component
research_status: extracted
decision: candidate
environment: installed
evidence:
  - "docs/setup/workstation.md · Installed Agents"
---

# QA Architect Agent

## Summary
Agent responsible for validation, quality assurance and architectural consistency checks.

## At a Glance

| | |
|---|---|
| Category | Agents |
| Priority | High |
| Repository | Internal configuration (OpenCode ecosystem) |
| Documentation | N/A |
| Related ADRs | ADR-001 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Native |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Ensure outputs meet quality, consistency and architectural standards.

## Key Features
- Quality validation
- Architecture compliance checks
- Output verification
- Consistency enforcement

## Advantages
- Improves reliability
- Reduces architectural drift
- Enforces consistency

## Limitations
- Adds additional validation overhead
- Requires clear evaluation criteria

## Knowledge Extraction Score
9/10

## Architectural Role
Validation layer agent

## Recommended Usage
Use after implementation and before final commits

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): AGT-012 (ECC `tdd-guide`).
RPT-001
- Overlaps with AGT-003, AGT-009: same concept (review and validation); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Final quality gate in workflow.

</details>
