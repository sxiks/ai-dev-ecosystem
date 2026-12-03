---
id: UTL-004
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/patchy631/ai-engineering-hub"
---

# AI Engineering Hub

## Summary
Curated resource collection for AI engineering methodologies, tools and workflows.

## At a Glance

| | |
|---|---|
| Category | Utilities |
| Priority | Medium |
| Repository | https://github.com/patchy631/ai-engineering-hub |
| Documentation | https://github.com/patchy631/ai-engineering-hub |
| Related ADRs | ADR-001 |
| Last review | 2026-07-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). "Declared (unverified)" is the rating recorded before ADR-005, without evidence.

| Platform | Compatibility | Evidence | Declared (unverified) |
|----------|---------------|----------|-----------------------|
| OpenCode | Not Verified | — | High |
| Claude Code | Not Verified | — | High |
| Codex CLI | Not Verified | — | Medium |
| Gemini CLI | Not Verified | — | High |
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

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
