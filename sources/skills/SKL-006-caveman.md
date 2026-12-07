---
id: SKL-006
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-003-skills.md, docs/reviews/RPT-003-architecture-review.md, ADR-010, "https://github.com/JuliusBrussee/caveman"]
---

# Caveman Skills

## Summary
Skills that switch the agent to a terse response style for the whole session to save tokens, plus compression, review and refactoring workflows.

## At a Glance

| | |
|---|---|
| Category | Skills |
| Priority | High |
| Repository | https://github.com/JuliusBrussee/caveman |
| Documentation | https://github.com/JuliusBrussee/caveman |
| Related ADRs | ADR-001 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Grok Build | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Provide lightweight skill execution patterns for fast iteration workflows.

## Key Features
- Minimal instruction sets
- Fast execution patterns
- Lightweight design
- Easy adaptation

## Advantages
- Very simple to understand
- Fast execution
- Low overhead

## Limitations
- Limited complexity handling
- Requires extension for advanced workflows

## Knowledge Extraction Score
8/10

## Architectural Role
Lightweight skill layer

## Recommended Usage
Use for simple workflows and fast prototyping

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved for selective use

## Related Resources
- RPT-003 architecture review (2026-12-02): reference only; not adopted (ADR-010).
RPT-001

## Notes
Complementary to Karpathy Skills, not a replacement.

</details>
