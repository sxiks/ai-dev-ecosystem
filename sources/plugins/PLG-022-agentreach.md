---
id: PLG-022
kind: component
research_status: reviewed
decision: adopted
environment: unknown
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md]
---

# AgentReach (reach)

## Summary
Runs a local coding agent against any machine reachable over SSH: the agent's shell and file calls run on the target, and the server never receives the agent.

## At a Glance

| | |
|---|---|
| Category | Plugins · Remote execution tool · Domain: DevOps and infrastructure |
| Priority | Medium |
| Repository | https://github.com/bojieli/agentreach (reviewed at `b769293`) |
| Documentation | https://github.com/bojieli/agentreach#readme |
| Related ADRs | ADR-011 |
| Last review | 2026-12-03 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Adaptable | Documented, not tested: a custom tool that shadows the built-in one (README, How it works) | Shell remote; files through the shell |
| Claude Code | Fully Compatible | Documented, not tested: `CLAUDE_CODE_SHELL_PREFIX`; mirror mode for Read, Write and Edit (README) | — |
| Codex CLI | Adaptable | Documented, not tested: Codex remote-environment protocol (README) | Shell remote |
| Gemini CLI | Adaptable | Documented, not tested: generic route, reach's `bash` earlier on `PATH` (README) | Shell remote |
| Grok Build | Adaptable | Documented, not tested: generic route, reach's `bash` earlier on `PATH` (README) | Shell remote |

<details>
<summary>Details</summary>

## Key Features
- One SSH connection; no SSHFS, FUSE or file sync
- Exec mode and mirror mode
- Go, no dependencies

## Limitations
- Mirror mode wired up for Claude Code only
- Acts with the SSH user's rights on the target

## Evaluation
Not scored individually; selected by comparison in the RPT-004 or RPT-003 iteration 2 review. Community data not measured (T-126).

## Notes
License: MIT. Chosen over Panniantong/Agent-Reach by the maintainer on 2026-12-03 (PLG-023).
</details>
