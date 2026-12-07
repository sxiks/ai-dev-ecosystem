---
id: MOD-019
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# md-preview (Claude Code mod)

## Summary
Shows the Markdown files Claude edits, rendered like GitHub, in a pane next to the chat, before and after side by side.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/hamzafer/claude-code-mods — `mods/md-preview` (reviewed at `22f830d`) |
| Documentation | https://github.com/hamzafer/claude-code-mods#readme |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- GitHub-style rendering in a side pane
- Before and after view

## Limitations
- Interface pane: Claude Code terminal and desktop Code tab

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT. Useful for this documentation repository. No OpenCode equivalent found (gap).
</details>
