---
id: MET-001
kind: conceptual-pattern
research_status: reviewed
decision: adopted
environment: unknown
evidence: ["https://github.com/obra/superpowers (skills/brainstorming, skills/writing-plans at 22f0b46)", research/reports/RPT-005-engineering-utilities.md]
---

# Spec-Driven Development

## Summary
Engineering methodology where a specification is written and approved before code; per task in Superpowers, as living specifications in OpenSpec.

## At a Glance

| | |
|---|---|
| Category | Methodology · Domain: Cross-cutting |
| Priority | Critical |
| Repository | https://github.com/obra/superpowers — `skills/brainstorming`, `skills/writing-plans` (reviewed at `22f0b46`) |
| Documentation | https://github.com/obra/superpowers |
| Related ADRs | ADR-001, ADR-014 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Native | Documented, not tested: methodology carried by Superpowers skills, which run on every target platform (ECO-002) | — |
| Claude Code | Native | Documented, not tested: methodology carried by Superpowers skills, which run on every target platform (ECO-002) | — |
| Codex CLI | Native | Documented, not tested: methodology carried by Superpowers skills, which run on every target platform (ECO-002) | — |
| Gemini CLI | Native | Documented, not tested: methodology carried by Superpowers skills, which run on every target platform (ECO-002) | — |
| Grok Build | Native | Documented, not tested: methodology carried by Superpowers skills, which run on every target platform (ECO-002) | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- Source recorded: Superpowers brainstorming writes a design spec under `docs/superpowers/specs/` and writing-plans turns it into a plan before code (closes this file's part of T-114).
- Living specifications that outlast a task: MET-004 OpenSpec (selective).
- Ratings declared before ADR-005, without evidence: OpenCode Full, Claude Code Full, Codex CLI Full, Gemini CLI Full, Cursor Full.

## Earlier Content (recorded before the review)

## Purpose
Ensure every implementation begins with validated specifications instead of code.

## Core Principles
- Specification before implementation.
- Architecture before execution.
- Incremental delivery.
- Continuous validation.
- Documentation-driven engineering.

## Development Lifecycle
```text
Requirements
    ↓
Research
    ↓
Specification
    ↓
Architecture Review
    ↓
ADR
    ↓
Implementation
    ↓
Validation
    ↓
Documentation
```

## Advantages
- Improves consistency.
- Reduces architectural drift.
- Simplifies reviews.
- Produces reusable knowledge.

## Limitations
- Requires disciplined planning.
- Higher initial documentation effort.

## Knowledge Extraction Score
10/10

## Architectural Role
Primary engineering methodology.

## Recommended Usage
Apply to every implementation cycle.

## Adoption Note (recorded before ADR-004, without supporting evidence)
Adopted.

## Related Resources
- ECO-002
- WKF-001
- Overlaps with WKF-001, SKL-002, UTL-003: same concept (spec-driven development); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Official engineering methodology for this repository.

</details>
