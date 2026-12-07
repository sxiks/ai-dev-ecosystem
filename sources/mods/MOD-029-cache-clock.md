---
id: MOD-029
kind: component
research_status: reviewed
decision: reference
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# cache-clock (Claude Code mod)

## Summary
A prompt-cache line under the status line from Claude Code's own figures: time left while warm, hit rate and misses.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/hamzafer/claude-code-mods — `mods/cache-clock` (reviewed at `22f830d`) |
| Documentation | https://github.com/hamzafer/claude-code-mods#readme |
| Related ADRs | ADR-013 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | OpenCode equivalent: `opencode-cache-stats` (not reviewed) |
| Claude Code | Native | Documented, not tested: Claude Code mod (plugin with a hooks module) | — |
| Codex CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Gemini CLI | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |
| Grok Build | Platform-Specific | Depends on the Claude Code mods API (PLT-002, Mods) | Equivalent listed in Notes where one exists |

<details>
<summary>Details</summary>

## Key Features
- Cache time left and hit rate

## Limitations
- Overlaps with MOD-021 and MOD-004

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-021.

## Notes
License: MIT. Reference.
</details>
