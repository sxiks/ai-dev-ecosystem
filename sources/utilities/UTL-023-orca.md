---
id: UTL-023
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-008-alternative-platforms.md, docs/reviews/RPT-008-architecture-review.md]
---

# Orca

## Summary
Open-source desktop environment that runs terminal coding agents in parallel worktrees with the user's own subscriptions, with remote worktrees and optional bots.

## At a Glance

| | |
|---|---|
| Category | Utilities · Agentic development environment · Domain: Cross-cutting |
| Priority | Medium |
| Repository | https://github.com/stablyai/orca (reviewed at `11c8c894`) |
| Documentation | https://github.com/stablyai/orca#readme |
| Related ADRs | ADR-005 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Documented, not tested: agent identifier present in its source (`src/shared`) | — |
| Claude Code | Fully Compatible | Documented, not tested: agent identifier present in its source (`src/shared`) | — |
| Codex CLI | Fully Compatible | Documented, not tested: agent identifier present in its source (`src/shared`) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: agent identifier present in its source (`src/shared`) | — |
| Grok Build | Fully Compatible | Documented, not tested: agent identifier present in its source (`src/shared`) | — |

<details>
<summary>Details</summary>

## Key Features
- Parallel agents in worktrees, account switching and usage tracking
- Bots in Slack, Linear or GitHub (optional)
- macOS, Windows and Linux

## Limitations
- Anonymous usage data on by default with an opt-out (its telemetry documentation)
- Large application (about 40,000 files)

## Related Resources
UTL-022 Emdash Classic.

## Notes
License: MIT. Adopted with UTL-022 at the maintainer's request (2026-12-04); turn off usage data and leave the bots off unless needed.
</details>
