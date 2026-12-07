---
id: MCP-027
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-006-additional-references.md, docs/reviews/RPT-006-architecture-review.md]
---

# OpenAI Docs MCP

## Summary
Public, read-only MCP server hosted by OpenAI for its developer documentation; documentation only, no API calls and no key.

## At a Glance

| | |
|---|---|
| Category | MCP Servers · Documentation · Domain: AI engineering |
| Priority | Low |
| Repository | https://developers.openai.com/mcp (hosted; no repository) |
| Documentation | https://developers.openai.com/learn/docs-mcp |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: remote server added under `mcp.servers` (ADR-012); not listed by the source | — |
| Claude Code | Fully Compatible | Documented, not tested: `claude mcp add --transport http` (OpenAI documentation) | — |
| Codex CLI | Native | Documented, not tested: `codex mcp add openaiDeveloperDocs --url https://developers.openai.com/mcp` (OpenAI documentation) | — |
| Gemini CLI | Adaptable | Documented, not tested: remote HTTP server in Gemini CLI's MCP settings (PLT-004); not listed by the source | — |
| Grok Build | Fully Compatible | Documented, not tested: `~/.cursor/mcp.json` (OpenAI documentation) | — |

<details>
<summary>Details</summary>

## Key Features
- Search and read developers.openai.com and platform.openai.com pages

## Limitations
- Hosted service: queries go to OpenAI

## Related Resources
SKL-055, PLT-003.

## Notes
Selective: when working on Codex CLI or OpenAI APIs.
</details>
