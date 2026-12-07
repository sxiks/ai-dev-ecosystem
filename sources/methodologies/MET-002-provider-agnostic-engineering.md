---
id: MET-002
kind: conceptual-pattern
research_status: reviewed
decision: adopted
environment: unknown
evidence: ["https://github.com/obra/superpowers (docs/porting-to-a-new-harness.md at 22f0b46)", research/reports/RPT-005-engineering-utilities.md, ADR-005]
---

# Provider-Agnostic Engineering

## Summary
Methodology of keeping workflows and components portable between AI platforms instead of tying them to one provider.

## At a Glance

| | |
|---|---|
| Category | Methodology · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/obra/superpowers — `docs/porting-to-a-new-harness.md` (reviewed at `22f0b46`) |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-005, ADR-012 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: a principle applied through ADR-005 to every resource file | — |
| Claude Code | Native | Documented, not tested: a principle applied through ADR-005 to every resource file | — |
| Codex CLI | Native | Documented, not tested: a principle applied through ADR-005 to every resource file | — |
| Gemini CLI | Native | Documented, not tested: a principle applied through ADR-005 to every resource file | — |
| Grok Build | Native | Documented, not tested: a principle applied through ADR-005 to every resource file | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- Source recorded: Superpowers' porting guide for new harnesses (closes this file's part of T-114).
- The project applies it through ADR-005 (multi-platform component model) and ADR-012 (OpenCode 2).
- Ratings declared before ADR-005, without evidence: OpenCode Yes, Claude Code Yes, Codex CLI Yes, Gemini CLI Yes, Cursor Yes.

## Earlier Content (recorded before the review)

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
