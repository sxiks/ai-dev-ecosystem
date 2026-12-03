---
id: UTL-001
kind: component
research_status: extracted
decision: candidate
environment: unknown
evidence:
  - "https://github.com/microsoft/markitdown"
---

# MarkItDown

## Summary
Utility tool for converting and processing structured documents into Markdown format.

## At a Glance

| | |
|---|---|
| Category | Utilities |
| Priority | Medium |
| Repository | https://github.com/microsoft/markitdown |
| Documentation | https://github.com/microsoft/markitdown |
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
| Cursor | Not Verified | — | High |

<details>
<summary>Details</summary>

## Purpose
Standardize document transformation into Markdown for knowledge base ingestion.

## Key Features
- Document to Markdown conversion
- Structured parsing
- Content normalization
- Multi-format support

## Advantages
- Improves documentation consistency
- Useful for ingestion pipelines
- Lightweight utility

## Limitations
- Narrow scope functionality
- Requires preprocessing for complex formats

## Knowledge Extraction Score
8/10

## Architectural Role
Documentation processing utility

## Recommended Usage
Use for converting external documentation into knowledge base format

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001

## Notes
Support tool for knowledge ingestion workflows.

</details>
