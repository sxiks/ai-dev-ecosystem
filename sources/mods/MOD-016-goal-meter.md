---
id: MOD-016
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# Goal Meter (Claude Code mod)

## Summary
Progress bar and ETA for `/goal`, built from Claude's own task plan, with every chat's goal in one pane.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code interface mod · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/nateherkai/claude-code-mods — `goal-meter` (reviewed at `33a936f`) |
| Documentation | https://github.com/nateherkai/claude-code-mods#goal-meter |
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
- Line above the prompt and footer with percentage and ETA
- `/goals` pane with the task list of every chat from the last 12 hours

## Limitations
- Depends on Claude Code's `/goal` and task plan

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Related Resources
MOD-017 (mission-control).

## Notes
License: MIT. No OpenCode equivalent found (gap): OpenCode 2 has no todo tool by default (ADR-012). Sends no extra requests to Claude.
</details>
