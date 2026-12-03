---
id: ECO-003
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence:
  - "research/reports/RPT-001-ecosystems.md"
  - "docs/reviews/RPT-001-architecture-review.md"
  - "docs/decisions/ADR-002-selective-ecc-adoption.md"
---

# ECC

## Summary
Collection of AI components including agents, skills and MCP-like modules designed for selective integration.

## At a Glance

| | |
|---|---|
| Category | Ecosystem |
| Priority | High |
| Repository | https://github.com/affaan-m/ECC |
| Documentation | https://github.com/affaan-m/ECC |
| Related ADRs | ADR-002 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Provide curated reusable components for augmentation of the primary ecosystem.

## Key Features
- Large library of agents and skills
- Modular components
- Reusable MCP-like tools
- Multi-framework compatibility

## Advantages
- Large component ecosystem
- Flexible integration options
- High reuse potential

## Limitations
- Risk of redundancy
- Requires strict filtering
- Not designed as full architecture

## Knowledge Extraction Score
8/10

## Architectural Role
Component library (not full framework)

## Recommended Usage
Selective extraction of high-value agents, skills and MCPs only

## Adoption Decision
Partial adoption. No full installation permitted.

## Related Resources
RPT-001

## Notes
Only curated components may enter the setup automation (ADR-007).

</details>
