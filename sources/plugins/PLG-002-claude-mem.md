---
id: PLG-002
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/thedotmack/claude-mem"]
---

# Claude Mem

## Summary
Memory persistence plugin for maintaining contextual state across sessions.

## At a Glance

| | |
|---|---|
| Category | Plugins · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/thedotmack/claude-mem |
| Documentation | https://github.com/thedotmack/claude-mem |
| Related ADRs | ADR-002, ADR-011 |
| Last review | 2026-12-02 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). Ratings declared before ADR-005, without evidence, are kept in the Notes.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Not Verified | — | — |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Not Verified | — | — |
| Gemini CLI | Not Verified | — | — |
| Grok Build | Not Verified | — | — |

<details>
<summary>Details</summary>

## Purpose
Enable persistent memory and context retention in AI workflows.

## Key Features
- Session memory persistence
- Context retention
- Retrieval of past interactions
- Lightweight memory layer

## Advantages
- Improves long-term context handling
- Lightweight integration
- Useful for iterative workflows

## Limitations
- Requires careful memory management
- Risk of context pollution

## Knowledge Extraction Score
8/10

## Architectural Role
Memory augmentation layer

## Recommended Usage
Use for persistent agent memory across sessions

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved for selective use

## Related Resources
RPT-001
- Overlaps with MCP-002, MCP-010: same concept (memory and state persistence); relation type (derived, forked, extended) not yet established (D-06).

## Notes
Must be controlled to avoid context overload.

RPT-004 review (2026-12-02): Reference only in the RPT-004 architecture review (ADR-011): memory with a promoted cloud service, overlapping with the installed Engram MCP. Declared compatibility before ADR-005, without evidence: OpenCode Medium, Claude Code High, Codex CLI Low, Gemini CLI Low, Cursor Medium.

</details>
