---
id: PLG-001
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, "https://github.com/anthropics/claude-plugins-official"]
---

# Claude Official Plugins

## Summary
Official plugin ecosystem providing extensibility for Claude-based workflows.

## At a Glance

| | |
|---|---|
| Category | Plugins · Domain: Cross-cutting |
| Priority | High |
| Repository | https://github.com/anthropics/claude-plugins-official |
| Documentation | https://github.com/anthropics/claude-plugins-official |
| Related ADRs | ADR-001, ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md). Ratings declared before ADR-005, without evidence, are kept in the Notes.

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Claude Code plugin format | Equivalents per adopted plugin, in PLG-015 to PLG-020 |
| Claude Code | Native | Documented, not tested: Claude Code plugin from the official marketplace | — |
| Codex CLI | Platform-Specific | Claude Code plugin format | Equivalents per adopted plugin, in PLG-015 to PLG-020 |
| Gemini CLI | Platform-Specific | Claude Code plugin format | Equivalents per adopted plugin, in PLG-015 to PLG-020 |
| Grok Build | Platform-Specific | Claude Code plugin format | Equivalents per adopted plugin, in PLG-015 to PLG-020 |

<details>
<summary>Details</summary>

## Purpose
Extend Claude Code capabilities through official plugin system.

## Key Features
- Official plugin architecture
- Extensibility framework
- Tool integration support
- Standardized plugin interface

## Advantages
- Official support
- Stable integration model
- Structured extensibility

## Limitations
- Limited to Claude ecosystem
- Dependency on Anthropic tooling

## Knowledge Extraction Score
9/10

## Architectural Role
Plugin system foundation

## Recommended Usage
Use only officially supported plugins for Claude workflows

## Adoption Note (recorded before ADR-004, without supporting evidence)
Approved for Claude ecosystem integration

## Related Resources
RPT-001

## Notes
Primary plugin system for Claude-based tools.

RPT-004 review (2026-12-02): Selective adoption in the RPT-004 architecture review (ADR-011): `pyright-lsp`, `typescript-lsp`, `security-guidance`, `hookify`, `claude-md-management`, `session-report` (PLG-015 to PLG-020) and `theme-examples` (MOD-009). Declared compatibility before ADR-005, without evidence: OpenCode Medium, Claude Code Native, Codex CLI Low, Gemini CLI Low, Cursor Medium.

</details>
