---
id: MET-003
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/obra/superpowers (section not documented)"
---

# Bootstrap Philosophy

## Summary
Methodology that prioritizes creating reusable foundations before expanding functionality.

## At a Glance

| | |
|---|---|
| Category | Methodology |
| Priority | High |
| Repository | Superpowers |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | - ADR-001 |
| Last review | 2026-07-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | Full |
| Claude Code | Not Verified | — | Full |
| Codex CLI | Not Verified | — | Full |
| Gemini CLI | Not Verified | — | Full |
| Cursor | Not Verified | — | Full |

<details>
<summary>Details</summary>

## Purpose
Build reusable infrastructure before adding specialized components.

## Core Principles
- Foundation first.
- Reusable architecture.
- Progressive expansion.
- Knowledge preservation.
- Continuous refinement.

## Bootstrap Flow
```text
Architecture
    ↓
Knowledge Base
    ↓
Reusable Components
    ↓
Implementation
    ↓
Automation
    ↓
Optimization
```

## Advantages
- Reduces technical debt.
- Promotes reuse.
- Simplifies maintenance.
- Encourages modular growth.

## Limitations
- Slower initial progress.
- Requires architectural discipline.

## Knowledge Extraction Score
10/10

## Architectural Role
Repository growth strategy.

## Recommended Usage
Apply when expanding the knowledge base.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related Resources
- ECO-002
- WKF-001

## Notes
Defines the long-term evolution strategy of the repository.

</details>
