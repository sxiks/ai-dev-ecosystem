---
id: MOD-018
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# usage-meter (Claude Code mod)

## Summary
Small bars above the prompt with the plan's 5-hour and 7-day usage, the reset countdown and the session's cost.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/hamzafer/claude-code-mods — `mods/usage-meter` (reviewed at `22f830d`) |
| Documentation | https://github.com/hamzafer/claude-code-mods#readme |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | OpenCode equivalent: MOD-010 `opencode-quota` |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- 5-hour and 7-day plan usage
- Reset countdown and session cost

## Limitations
- Plan limits come from Claude Code's own usage data

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-004 (token-weather), MOD-010 (opencode-quota).

## Notes
License: MIT.
</details>
