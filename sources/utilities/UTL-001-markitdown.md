---
id: UTL-001
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# MarkItDown

## Summary
Converts PDF, Office files, HTML, images, audio and other formats to Markdown for LLM input, from Python, the command line or an MCP server.

## At a Glance

| | |
|---|---|
| Category | Utilities · Document conversion · Domain: AI engineering; Data analysis; Data engineering |
| Priority | Medium |
| Repository | https://github.com/microsoft/markitdown (reviewed at `06dd724`) |
| Documentation | https://github.com/microsoft/markitdown#readme |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: command-line tool and Python library independent of the platform; MCP server `markitdown-mcp` for platforms that configure MCP servers | — |
| Claude Code | Fully Compatible | Documented, not tested: command-line tool and Python library independent of the platform; MCP server `markitdown-mcp` for platforms that configure MCP servers | — |
| Codex CLI | Fully Compatible | Documented, not tested: command-line tool and Python library independent of the platform; MCP server `markitdown-mcp` for platforms that configure MCP servers | — |
| Gemini CLI | Fully Compatible | Documented, not tested: command-line tool and Python library independent of the platform; MCP server `markitdown-mcp` for platforms that configure MCP servers | — |
| Grok Build | Fully Compatible | Documented, not tested: command-line tool and Python library independent of the platform; MCP server `markitdown-mcp` for platforms that configure MCP servers | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- License MIT; Python 3.10 to 3.14; MCP server package `markitdown-mcp`.
- Adopted without the Azure Document Intelligence, Azure Content Understanding and YouTube extras, which call external services; third-party plugins stay off (default).
- Ratings declared before ADR-005, without evidence: OpenCode High, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor High.

## Earlier Content (recorded before the review)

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
