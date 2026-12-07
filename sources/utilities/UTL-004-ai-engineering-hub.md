---
id: UTL-004
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# AI Engineering Hub

## Summary
Collection of 93 tutorial projects on LLMs, RAG and agents.

## At a Glance

| | |
|---|---|
| Category | Utilities · Learning material · Domain: AI engineering |
| Priority | Low |
| Repository | https://github.com/patchy631/ai-engineering-hub (reviewed at `042aeb5`) |
| Documentation | https://github.com/patchy631/ai-engineering-hub#readme |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | Learning material, not installed | — |
| Claude Code | Not Verified | Learning material, not installed | — |
| Codex CLI | Not Verified | Learning material, not installed | — |
| Gemini CLI | Not Verified | Learning material, not installed | — |
| Grok Build | Not Verified | Learning material, not installed | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- License MIT; last commit 2026-10-30.
- Reference: learning material, not a tool to install.
- Ratings declared before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI High, Cursor High.

## Earlier Content (recorded before the review)

## Purpose
Provide reference material for AI engineering practices and ecosystem design.

## Key Features
- AI engineering references
- Workflow examples
- Tool comparisons
- Educational material

## Advantages
- Broad coverage of AI engineering topics
- Useful for learning and reference
- Aggregated knowledge source

## Limitations
- Not a production tool
- Requires filtering for relevance

## Knowledge Extraction Score
8/10

## Architectural Role
Knowledge reference layer

## Recommended Usage
Use as supporting reference for ecosystem design decisions

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved for reference only

## Related Resources
RPT-001

## Notes
Do not directly implement; use only for guidance.

</details>
