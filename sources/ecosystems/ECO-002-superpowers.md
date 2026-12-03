---
id: ECO-002
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence:
  - "research/reports/RPT-001-ecosystems.md"
  - "docs/reviews/RPT-001-architecture-review.md"
  - "docs/decisions/ADR-001-primary-ecosystem.md"
  - "ADR-012"
---

# Superpowers

## Summary
Modular AI development ecosystem designed for structured agent workflows, reproducibility and cross-platform compatibility.

## At a Glance

| | |
|---|---|
| Category | Ecosystem |
| Priority | Critical |
| Repository | https://github.com/obra/superpowers |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-001, ADR-012 |
| Last review | 2026-12-03 (OpenCode compatibility only; the rest of the file dates from 2026-07-02) |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Fully Compatible | Documented, not tested: the source ships one OpenCode plugin for OpenCode 1 and 2; OpenCode 2 needs OpenCode 2.0.4 or later and Superpowers v6.4.1 or later (`.opencode/INSTALL.md`, `docs/README.opencode.md`; ADR-012) | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | High |
| Gemini CLI | Not Verified | — | High |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Primary methodological foundation for AI workflow architecture in this project.

## Key Features
- Modular agent system
- Structured workflows
- Cross-platform compatibility
- Reproducible execution patterns
- Tool-agnostic design

## Advantages
- Strong architectural consistency
- High portability
- Active development
- Clear separation of concerns

## Limitations
- Learning curve moderate
- Requires structured adoption

## Knowledge Extraction Score
10/10

## Architectural Role
Primary ecosystem foundation

## Recommended Usage
Base framework for all agent and workflow design

## Adoption Decision
Fully adopted as core ecosystem

## Related Resources
RPT-001

## Notes
All other ecosystems must align conceptually with this system.

</details>
