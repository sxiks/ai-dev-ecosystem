---
id: MOD-009
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-013]
---

# Theme Examples (Claude Code desktop)

## Summary
Official plugin with thirty-eight scenes to paint behind the Claude Code desktop window, light and dark.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/anthropics/claude-plugins-official — `plugins/theme-examples` (reviewed at `e599fbc`) |
| Documentation | https://github.com/anthropics/claude-plugins-official#readme |
| Related ADRs | ADR-011, ADR-013 |
| Last review | 2026-12-02 |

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
- Backdrops for the desktop window, matching light and dark mode
- Example code for writing new themes

## Adapter Requirements
None on Claude Code. OpenCode uses its native OpenCode 2 themes (MOD-012 rejected, ADR-012).

## Limitations
- Desktop app only (window backdrop)
- A theme is executable mod code with the same access as other mods

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
OpenCode equivalent: OpenCode 2 native themes (PLT-001, Themes); MOD-012 rejected by ADR-012.

## Notes
License: Apache 2.0.

</details>
