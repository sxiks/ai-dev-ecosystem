---
id: MOD-004
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-013]
---

# token-weather (Claude Code mod)

## Summary
Official sample mod that draws a forecast of the context window above the prompt.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-code-playground — `claude-code/mods/token-weather` (reviewed at `569c528`) |
| Documentation | https://github.com/anthropics/claude-code-playground#readme |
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
- Band above the prompt with context usage
- Complete plugin with a README that explains how it was built

## Adapter Requirements
None on Claude Code. OpenCode equivalent: `opencode-quota` (MOD-010).

## Limitations
- Sample shared as is, without support
- Interface: Claude Code terminal and desktop Code tab

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
OpenCode equivalent: MOD-010.

## Notes
License: Apache 2.0.

</details>
