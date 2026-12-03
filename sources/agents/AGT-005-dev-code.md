---
id: AGT-005
kind: component
research_status: extracted
decision: candidate
environment: installed
evidence:
  - "docs/setup/workstation.md · Installed Agents"
---

# Dev Code Agent

## Summary
Agent focused on software development assistance, refactoring and iterative code improvement.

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
Support iterative development and code improvement workflows.

## Key Features
- Code refactoring
- Debugging assistance
- Iterative improvement
- Pattern recognition

## Advantages
- Improves code quality
- Supports iterative workflows
- Flexible usage

## Limitations
- Requires structured prompts
- Dependent on user context quality

## Knowledge Extraction Score
8/10

## Architectural Role
Development assistant agent

## Recommended Usage
Use for refactoring and iterative development

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
- Concrete components (RPT-002 architecture review, 2026-12-02): Superpowers implementer prompt in `subagent-driven-development` (ECO-002).
RPT-001

## Notes
Supports build agent workflows.

</details>
