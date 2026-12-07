---
id: UTL-024
kind: component
research_status: reviewed
decision: selective
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Claude Squad

## Summary
Small terminal manager that runs several coding agents in separate tmux sessions and git worktrees.

## At a Glance

| | |
|---|---|
| Category | Utilities · Agentic development environment · Domain: Cross-cutting |
| Priority | Low |
| Repository | https://github.com/smtg-ai/claude-squad (reviewed at `070eb93`) |
| Documentation | https://github.com/smtg-ai/claude-squad#readme |
| Related ADRs | ADR-005 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: any local agent command can be launched (README) | — |
| Claude Code | Native | Documented, not tested: default agent (README) | — |
| Codex CLI | Fully Compatible | Documented, not tested: listed in the README | — |
| Gemini CLI | Fully Compatible | Documented, not tested: listed in the README | — |
| Grok Build | Adaptable | Documented, not tested: any local agent command can be launched (README) | — |

<details>
<summary>Details</summary>

## Key Features
- tmux and git worktrees
- Very small (86 files)

## Limitations
- Terminal only

## Notes
License: AGPL-3.0, used unchanged. Selective: light option for a light laptop.
</details>
