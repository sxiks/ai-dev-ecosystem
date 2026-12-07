---
id: MOD-015
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-013]
---

# Collision Guard (Claude Code mod)

## Summary
Asks before Claude edits a file that another open chat changed in the last 30 minutes, and offers to move the work to a git worktree.

## At a Glance

| | |
|---|---|
| Category | Mods · Claude Code behavior mod · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/nateherkai/claude-code-mods — `collision-guard` (reviewed at `33a936f`) |
| Documentation | https://github.com/nateherkai/claude-code-mods#collision-guard |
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
- Proceed, move to a worktree or cancel
- `/guard`, `/guard off`, `/guard window <minutes>`

## Limitations
- Only sees chats on the same machine
- Needs Claude Code 2.1.287 or later

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT. No OpenCode equivalent found (gap). Adds nothing to Claude's prompt.
</details>
