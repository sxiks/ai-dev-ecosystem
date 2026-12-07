---
id: AGT-006
kind: component
research_status: reviewed
decision: reference
environment: installed
evidence:
  - "docs/setup/workstation.md · Installed Agents"
---

# Doc Master Agent

## Summary
Agent responsible for generating, maintaining and structuring technical documentation.

## At a Glance

| | |
|---|---|
| Category | Agents |
| Priority | High |
| Repository | Internal configuration (OpenCode ecosystem) |
| Documentation | N/A |
| Related ADRs | ADR-001 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Native |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Review 2026-12-03 (Phase 5 closure, T-114)
- The maintainer's own OpenCode agent, installed on the workstation (docs/setup/workstation.md). Whether it is kept, rewritten with OpenCode 2 fields or retired is decided in Phase 8 (T-127).


## Purpose
Maintain consistent and structured documentation across the knowledge base.

## Key Features
- Documentation generation
- Markdown structuring
- Knowledge organization
- Standardization enforcement

## Advantages
- Ensures documentation consistency
- Reduces structural drift
- Improves readability

## Limitations
- Requires strict formatting rules
- Can over-standardize if misused

## Knowledge Extraction Score
9/10

## Architectural Role
Documentation layer agent

## Recommended Usage
Use for all documentation creation and updates

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): None selected; documentation agent postponed (RPT-002 architecture review).
RPT-001

## Notes
Core documentation enforcement agent.

</details>
