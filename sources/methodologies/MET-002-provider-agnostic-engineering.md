---
id: MET-002
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/obra/superpowers (section not documented)"
---

# Provider-Agnostic Engineering

## Summary
Methodology focused on minimizing dependency on a single AI provider.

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
| OpenCode | Not Verified | — | Yes |
| Claude Code | Not Verified | — | Yes |
| Codex CLI | Not Verified | — | Yes |
| Gemini CLI | Not Verified | — | Yes |
| Cursor | Not Verified | — | Yes |

<details>
<summary>Details</summary>

## Purpose
Design reusable workflows compatible with multiple AI coding platforms.

## Core Principles
- Vendor independence.
- Portable workflows.
- Standardized documentation.
- Reusable prompts.
- Modular architecture.

## Advantages
- Long-term maintainability.
- Lower migration cost.
- Greater ecosystem flexibility.
- Reusable engineering assets.

## Limitations
- Avoids provider-specific optimizations.
- Requires abstraction layers.

## Knowledge Extraction Score
10/10

## Architectural Role
Cross-platform engineering foundation.

## Recommended Usage
Apply to all new resources and workflows.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related Resources
- ECO-002
- WKF-001
- WKF-002

## Notes
All repository documentation should follow this methodology.

</details>
