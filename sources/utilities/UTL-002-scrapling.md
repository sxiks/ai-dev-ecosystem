---
id: UTL-002
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-005-engineering-utilities.md, docs/reviews/RPT-005-architecture-review.md]
---

# Scrapling

## Summary
Python web scraping framework with HTTP fetchers, browsers, parsing, spiders, Markdown output, an MCP server and an agent skill.

## At a Glance

| | |
|---|---|
| Category | Utilities · Web data extraction · Domain: Data engineering; Data analysis |
| Priority | Medium |
| Repository | https://github.com/D4Vinci/Scrapling (reviewed at `03860ac`) |
| Documentation | https://scrapling.readthedocs.io |
| Related ADRs | — |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: Python library and CLI independent of the platform; MCP server and agent skill (README) | — |
| Claude Code | Fully Compatible | Documented, not tested: Python library and CLI independent of the platform; MCP server and agent skill (README) | — |
| Codex CLI | Fully Compatible | Documented, not tested: Python library and CLI independent of the platform; MCP server and agent skill (README) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: Python library and CLI independent of the platform; MCP server and agent skill (README) | — |
| Grok Build | Fully Compatible | Documented, not tested: Python library and CLI independent of the platform; MCP server and agent skill (README) | — |

<details>
<summary>Details</summary>

## Review 2026-12-03 (RPT-005, Iteration 1)
- License BSD-3-Clause; Python 3.10 or later.
- Selective: public pages and the user's own sites only. Not used to get past anti-bot protection (stealth browsers, Cloudflare challenges) or with paid proxies; its main sponsors sell proxies.
- Ratings declared before ADR-005, without evidence: OpenCode Medium, Claude Code High, Codex CLI Medium, Gemini CLI Medium, Cursor Medium.

## Earlier Content (recorded before the review)

## Purpose
Enable extraction of structured data from external web resources for research purposes.

## Key Features
- Web scraping engine
- Structured data extraction
- Lightweight scraping workflows
- Flexible parsing system

## Advantages
- Useful for research automation
- Lightweight design
- Flexible extraction

## Limitations
- Risk of breaking changes in external sites
- Requires maintenance of selectors

## Knowledge Extraction Score
8/10

## Architectural Role
Data extraction utility

## Recommended Usage
Use for controlled data extraction from research sources

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved

## Related Resources
RPT-001

## Notes
Must be used with caution due to external dependency risks.

</details>
