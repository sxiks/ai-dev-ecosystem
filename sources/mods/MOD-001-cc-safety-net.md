---
id: MOD-001
kind: component
research_status: reviewed
decision: adopted
evidence: [research/reports/RPT-004-plugins-mcps-mods.md, docs/reviews/RPT-004-architecture-review.md, ADR-011, ADR-012, ADR-013]
---

# CC Safety Net

## Summary
Blocks destructive commands and access to secrets (SSH keys, `.env` files) before a coding agent's tool call runs.

## At a Glance

| | |
|---|---|
| Category | Mods · Cross-environment guard · Domain: Cybersecurity |
| Priority | High |
| Repository | https://github.com/kenryu42/claude-code-safety-net (reviewed at `dca2a22`) |
| Documentation | https://github.com/kenryu42/claude-code-safety-net#readme |
| Related ADRs | ADR-011, ADR-012, ADR-013 |
| Last review | 2026-12-08 |

## Platform Compatibility

Scale and evidence rules: [ADR-005](../../docs/decisions/ADR-005-multi-platform-component-model.md).

| Platform | Compatibility | Evidence | Preserved / lost functionality |
|----------|---------------|----------|--------------------------------|
| OpenCode | Fully Compatible | Tested on GPU workstation profile, 2026-12-08 and Tested on light laptop profile, 2026-12-08: OpenCode 2.4.5, cc-safety-net 2.9.2 installed with `opencode plugin add cc-safety-net@latest` (the `-g` flag of OpenCode 1 does not exist in OpenCode 2) — after the permission prompt was approved, it blocked `git reset --hard HEAD` and `rm -rf` on a path outside the project | — |
| Claude Code | Fully Compatible | Tested on GPU workstation profile, 2026-12-08 and Tested on light laptop profile, 2026-12-08: Claude Code 2.1.339, `/plugin marketplace add kenryu42/cc-marketplace` and `/plugin install cc-safety-net@cc-marketplace` — its PreToolUse hook blocked `git reset --hard HEAD` (rule `git.reset-hard`) and `rm -rf` outside the working directory (rule `rm.recursive-force-outside-cwd`, even for a missing path); `rm -rf` on a path inside the project ran. Asked to run the command anyway, the agent refused to work around the block | — |
| Codex CLI | Fully Compatible | Documented, not tested: the source lists Codex CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Gemini CLI | Fully Compatible | Documented, not tested: the source lists Gemini CLI as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |
| Grok Build | Fully Compatible | Documented, not tested: the source lists Cursor as supported (README, Supported coding CLIs; also GitHub Copilot CLI) | — |

<details>
<summary>Details</summary>

## Key Features
- Parses what a command does before it runs
- Blocks destructive commands and secret access
- Installation guides per coding CLI

## Adapter Requirements
Installed per platform with the source's own installation guide; on OpenCode as a plugin, elsewhere as hooks.

## Limitations
- The README carries sponsor links to model relay services, unrelated to the tool
- Renamed in version 2.0.0: the plugin, npm package and command are `cc-safety-net`; guides that say `safety-net@cc-marketplace` are outdated
- Default mode allows `rm -rf` inside the project; strict mode (`CC_SAFETY_NET_STRICT=1`) also asks for it and blocks commands it cannot parse
- `npx -y cc-safety-net doctor` reports where it is active

## Evaluation
Not scored individually; selected by comparison in the RPT-004 architecture review.

## Related Resources
Replaces the need for a per-platform guard; complements the `blast-radius` mod on Claude Code.

## Notes
License: MIT.

</details>
