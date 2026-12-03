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

## Repository
https://github.com/JuliusBrussee/caveman

## Official Documentation
https://github.com/JuliusBrussee/caveman

## Category
Skills

## Priority
High

## Purpose
Provide lightweight skill execution patterns for fast iteration workflows.

## Key Features
- Minimal instruction sets
- Fast execution patterns
- Lightweight design
- Easy adaptation

## Platform Compatibility

Values follow ADR-005. "Declared" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | Medium |
| Cursor | Not Verified | — | High |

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

## Related ADRs
ADR-001

## Related Resources
- RPT-003 architecture review (2026-12-02): reference only; not adopted (ADR-010).
RPT-001

## Last Review
2026-07-02

## Notes
Complementary to Karpathy Skills, not a replacement.
