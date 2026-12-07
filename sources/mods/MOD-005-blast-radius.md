---
id: MOD-005
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-013]
---

# blast-radius (Claude Code mod)

## Summary
Official sample mod that holds a risky shell command, such as `rm -rf` or a force push, shows what it would change and asks to proceed or cancel.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cybersecurity |
| Priority | Medium |
| Repository | https://github.com/anthropics/claude-code-playground — `claude-code/mods/blast-radius` (reviewed at `569c528`) |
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
- Holds risky commands before they run
- Shows the expected change with buttons to proceed or cancel

## Adapter Requirements
None on Claude Code. On other platforms the guard part is covered by CC Safety Net (MOD-001), without the preview.

## Limitations
- Sample shared as is, without support
- Runs processes to preview changes

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Cross-environment guard: MOD-001.

## Notes
License: Apache 2.0.

</details>
